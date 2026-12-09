#!/usr/bin/env python3
"""Health check for seo-geo-hub Markdown docs.

Offline checks (run on every PR/push):
- Consistent reading-depth grade (📖 / • / unmarked) per canonical external URL.
- Valid `〔文档 YYYY-MM-DD|文档日期未见，核验 YYYY-MM-DD〕` tag and consistent
  document date on every `📖` entry.
- Non-table `•` descriptions stay within 30 Chinese characters.
- Consistent column counts across Markdown tables.

Live checks (run on schedule / workflow_dispatch):
- HTTP reachability of every unique external URL (HEAD when no date check is
  needed, gzipped GET otherwise).
- Final-URL redirect detection.
- `Last updated` / modified-date drift detection for `📖` docs.
"""

from __future__ import annotations

import argparse
import gzip
import http.client
import os
import re
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
import zlib
from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime
from html.parser import HTMLParser
from typing import Iterable

URL_RE = re.compile(r'https?://[^\s\)\]`<>"]+')
INLINE_CODE_RE = re.compile(r'`[^`]+`')
PIPE_RE = re.compile(r'(?<!\\)\|')
BOOK_TAG_RE = re.compile(r'〔(文档 (\d{4}-\d{2}-\d{2})|文档日期未见)，核验 (\d{4}-\d{2}-\d{2})〕')
HANZI_RE = re.compile(r'[一-鿿]')
ISO_PREFIX_RE = re.compile(r'^(\d{4}-\d{2}-\d{2})')

VISIBLE_ISO_RE = re.compile(r'Last updated\s+(\d{4}-\d{2}-\d{2})')
VISIBLE_MONTH_PATTERNS = [
    re.compile(r'Published Date:\s*([A-Z][a-z]+\s+\d{1,2},\s+\d{4})'),
    re.compile(r'Last Updated:\s*(?:[A-Za-z]+,\s*)?([A-Z][a-z]+\s+\d{1,2},\s+\d{4})'),
    re.compile(r'Update on\s+([A-Z][a-z]+\s+\d{1,2},\s+\d{4})'),
    re.compile(r'Last updated\s+([A-Z][a-z]+\s+\d{1,2},\s+\d{4})'),
]

EXCLUDED_PREFIXES = (".git", ".github", ".omx", os.path.join("automation", "self-driving-seo"))
MAX_BODY_BYTES = 2 * 1024 * 1024

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


@dataclass
class LinkOccurrence:
    rel_path: str
    lineno: int
    url: str
    canonical_url: str
    grade: str  # "📖", "•", "UNMARKED"
    doc_date: str | None  # "YYYY-MM-DD", "未见", or None
    verified_date: str | None
    summary_hanzi: int | None = None


@dataclass
class ScanResult:
    files: list[str] = field(default_factory=list)
    occurrences: list[LinkOccurrence] = field(default_factory=list)
    table_errors: list[str] = field(default_factory=list)


@dataclass
class LiveCheckItem:
    url: str
    category: str  # "ok", "redirect", "blocked", "broken"
    detail: str
    final_url: str | None = None
    recorded_date: str | None = None
    verified_date: str | None = None
    live_date: str | None = None
    drifted: bool = False


class _DateHTMLParser(HTMLParser):
    """Single-pass HTML parser extracting meta/time dates and visible text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.meta_dates: list[str] = []
        self.time_dates: list[str] = []
        self._text_parts: list[str] = []
        self._skip_depth = 0
        self._recent_text = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in ("script", "style", "noscript"):
            self._skip_depth += 1
            return

        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta":
            prop = (attr_map.get("property") or attr_map.get("name") or "").lower()
            if prop in ("article:modified_time", "og:updated_time"):
                iso = ISO_PREFIX_RE.match(attr_map.get("content", "").strip())
                if iso:
                    self.meta_dates.append(iso.group(1))
        elif tag == "time" and self._skip_depth == 0:
            if "last updated" in self._recent_text[-40:].lower():
                iso = ISO_PREFIX_RE.match(attr_map.get("datetime", "").strip())
                if iso:
                    self.time_dates.append(iso.group(1))

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("script", "style", "noscript") and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0 and data:
            self._text_parts.append(data)
            self._recent_text = (self._recent_text + data)[-60:]

    @property
    def visible_text(self) -> str:
        return " ".join(" ".join(self._text_parts).split())


def normalize_url(url: str) -> str:
    parsed = urllib.parse.urlsplit(url)
    path = parsed.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path, parsed.query, ""))


def collect_target_files(root: str) -> list[str]:
    files: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        if rel_dir == ".":
            rel_dir = ""
        dirnames[:] = sorted(
            d for d in dirnames
            if not any(
                os.path.join(rel_dir, d) == p or os.path.join(rel_dir, d).startswith(p + os.sep)
                for p in EXCLUDED_PREFIXES
            )
        )
        for name in sorted(filenames):
            if name.endswith(".md"):
                files.append(os.path.join(rel_dir, name) if rel_dir else name)
    return sorted(files)


def _mask_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)


def _find_markdown_link_start(line: str, url_start: int) -> int | None:
    if url_start < 2 or line[url_start - 2 : url_start] != "](":
        return None
    depth = 0
    for idx in range(url_start - 2, -1, -1):
        ch = line[idx]
        if ch == "]":
            depth += 1
        elif ch == "[":
            depth -= 1
            if depth == 0:
                return idx
    return None


def _split_table_cells(stripped_line: str) -> list[str]:
    return [c.strip() for c in PIPE_RE.split(stripped_line[1:-1])]


def detect_grade(line: str, url_start: int, is_table: bool) -> str:
    md_start = _find_markdown_link_start(line, url_start)
    before_link = line[:md_start] if md_start is not None else line[:url_start]
    tail = before_link.rstrip()
    if tail.endswith("📖"):
        return "📖"
    if tail.endswith("•"):
        return "•"

    # Only fall back to the row's topic cell for bare URLs placed in a table column.
    if is_table and md_start is None:
        cells = _split_table_cells(line.strip())
        for cell in cells[:2]:
            if cell.startswith("📖"):
                return "📖"
            if cell.startswith("•"):
                return "•"

    return "UNMARKED"


def scan_markdown_text(rel_path: str, text: str) -> tuple[list[LinkOccurrence], list[str]]:
    occurrences: list[LinkOccurrence] = []
    table_errors: list[str] = []
    in_code = False
    expected_cols: int | None = None

    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            expected_cols = None
            continue
        if in_code:
            continue

        is_table = stripped.startswith("|") and stripped.endswith("|")
        if is_table:
            cols = len(PIPE_RE.findall(stripped)) - 1
            if expected_cols is None:
                expected_cols = cols
            elif cols != expected_cols:
                table_errors.append(
                    f"{rel_path}:{lineno}: table column count mismatch (expected {expected_cols}, got {cols})"
                )
        else:
            expected_cols = None

        masked = _mask_inline_code(line)
        for match in URL_RE.finditer(masked):
            url = match.group(0).rstrip(".,;:")
            grade = detect_grade(line, match.start(), is_table)
            doc_date: str | None = None
            verified_date: str | None = None
            summary_hanzi: int | None = None

            if grade == "📖":
                tag = BOOK_TAG_RE.search(line)
                if tag:
                    doc_date = tag.group(2) if tag.group(2) else "未见"
                    verified_date = tag.group(3)
            elif grade == "•" and not is_table:
                after = line[match.end() :]
                if " — " in after:
                    desc = after.split(" — ", 1)[1].strip()
                    summary_hanzi = len(HANZI_RE.findall(desc))

            occurrences.append(
                LinkOccurrence(
                    rel_path=rel_path,
                    lineno=lineno,
                    url=url,
                    canonical_url=normalize_url(url),
                    grade=grade,
                    doc_date=doc_date,
                    verified_date=verified_date,
                    summary_hanzi=summary_hanzi,
                )
            )

    return occurrences, table_errors


def scan_repo(root: str, rel_files: Iterable[str] | None = None) -> ScanResult:
    files = list(rel_files) if rel_files is not None else collect_target_files(root)
    result = ScanResult(files=files)
    for rel in files:
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            occs, t_errs = scan_markdown_text(rel, fh.read())
        result.occurrences.extend(occs)
        result.table_errors.extend(t_errs)
    return result


def check_offline(scan: ScanResult) -> list[str]:
    errors = list(scan.table_errors)
    grades_by_url: dict[str, set[str]] = defaultdict(set)
    dates_by_url: dict[str, set[str]] = defaultdict(set)

    for occ in scan.occurrences:
        grades_by_url[occ.canonical_url].add(occ.grade)
        if occ.grade == "📖":
            if occ.doc_date is None or occ.verified_date is None:
                errors.append(
                    f"{occ.rel_path}:{occ.lineno}: 📖 entry missing 〔文档 YYYY-MM-DD|文档日期未见，核验 YYYY-MM-DD〕 for {occ.url}"
                )
            else:
                dates_by_url[occ.canonical_url].add(occ.doc_date)
        elif occ.grade == "•" and occ.summary_hanzi is not None and occ.summary_hanzi > 30:
            errors.append(
                f"{occ.rel_path}:{occ.lineno}: • summary exceeds 30 Chinese chars ({occ.summary_hanzi}) for {occ.url}"
            )

    for url, grades in sorted(grades_by_url.items()):
        if len(grades) > 1:
            errors.append(f"grade mismatch across files for {url}: {sorted(grades)}")

    for url, dates in sorted(dates_by_url.items()):
        if len(dates) > 1:
            errors.append(f"document date mismatch across files for {url}: {sorted(dates)}")

    return errors


def _parse_month_date(raw: str) -> str | None:
    for fmt in ("%B %d, %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(raw, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def extract_live_dates(html: str) -> tuple[str | None, str | None]:
    """Return (visible_date, meta_modified_date) as YYYY-MM-DD strings if present."""
    parser = _DateHTMLParser()
    parser.feed(html)
    parser.close()

    visible_candidates: list[str] = list(parser.time_dates)
    visible_text = parser.visible_text

    for m in VISIBLE_ISO_RE.finditer(visible_text):
        visible_candidates.append(m.group(1))
    for pat in VISIBLE_MONTH_PATTERNS:
        for m in pat.finditer(visible_text):
            parsed = _parse_month_date(m.group(1))
            if parsed:
                visible_candidates.append(parsed)

    visible_date = max(visible_candidates) if visible_candidates else None
    meta_date = max(parser.meta_dates) if parser.meta_dates else None
    return visible_date, meta_date


def is_date_drifted(
    recorded_date: str | None,
    verified_date: str | None,
    visible_date: str | None,
    meta_date: str | None,
) -> tuple[bool, str | None]:
    """Evaluate visible and meta update dates against recorded and verified baselines."""
    if visible_date:
        if (recorded_date and visible_date > recorded_date) or (
            verified_date and visible_date > verified_date
        ):
            return True, visible_date

    if meta_date and verified_date and meta_date > verified_date:
        return True, meta_date

    return False, visible_date or meta_date


def _read_decoded_body(resp: http.client.HTTPResponse) -> str:
    ctype = (resp.headers.get("Content-Type") or "").lower()
    if ctype and not any(t in ctype for t in ("text/", "html", "xml")):
        return ""
    raw = resp.read(MAX_BODY_BYTES)
    encoding = (resp.headers.get("Content-Encoding") or "").lower()
    if "gzip" in encoding:
        try:
            raw = gzip.decompress(raw)[:MAX_BODY_BYTES]
        except OSError:
            pass
    elif "deflate" in encoding:
        try:
            raw = zlib.decompress(raw)[:MAX_BODY_BYTES]
        except zlib.error:
            pass
    return raw.decode("utf-8", errors="ignore")


def _classify_error(exc: Exception, timeout: int) -> tuple[str, str]:
    if isinstance(exc, urllib.error.HTTPError):
        if exc.code in (403, 429):
            return "blocked", f"HTTP {exc.code} (bot-protected or rate-limited)"
        return "broken", f"HTTP {exc.code}"
    if isinstance(exc, TimeoutError) or (
        isinstance(exc, urllib.error.URLError) and isinstance(exc.reason, TimeoutError)
    ):
        return "blocked", f"Timeout after {timeout}s"
    return "broken", f"{type(exc).__name__}: {exc}"


def _open_with_retry(req: urllib.request.Request, timeout: int):
    for attempt in range(2):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as exc:
            if exc.code < 500 or attempt == 1:
                raise
        except (ConnectionResetError, http.client.RemoteDisconnected):
            if attempt == 1:
                raise
        except (ssl.SSLError, socket.gaierror, TimeoutError):
            raise
        except urllib.error.URLError as exc:
            if isinstance(exc.reason, (ssl.SSLError, socket.gaierror, TimeoutError)) or attempt == 1:
                raise


def probe_url(
    url: str,
    recorded_date: str | None,
    verified_date: str | None,
    timeout: int,
) -> LiveCheckItem:
    need_body = bool(verified_date)
    methods = ["GET"] if need_body else ["HEAD", "GET"]
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate",
    }

    last_err: Exception | None = None
    for method in methods:
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with _open_with_retry(req, timeout) as resp:
                final_url = resp.geturl()
                body = _read_decoded_body(resp) if (need_body and method == "GET") else ""
                if verified_date and body:
                    vis_d, meta_d = extract_live_dates(body)
                    drifted, live_date = is_date_drifted(recorded_date, verified_date, vis_d, meta_d)
                else:
                    drifted, live_date = False, None
                is_redirect = normalize_url(final_url) != normalize_url(url)
                category = "redirect" if is_redirect else "ok"
                detail = f"HTTP {resp.status}" + (f" -> {final_url}" if is_redirect else "")
                return LiveCheckItem(
                    url=url,
                    category=category,
                    detail=detail,
                    final_url=final_url,
                    recorded_date=recorded_date,
                    verified_date=verified_date,
                    live_date=live_date,
                    drifted=drifted,
                )
        except urllib.error.HTTPError as exc:
            # Some servers (e.g. support.google.com) return 404/400 instead of 405 to HEAD.
            if method == "HEAD" and exc.code in (400, 404, 405, 501):
                continue
            last_err = exc
            break
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            break

    assert last_err is not None
    category, detail = _classify_error(last_err, timeout)
    return LiveCheckItem(
        url=url,
        category=category,
        detail=detail,
        recorded_date=recorded_date,
        verified_date=verified_date,
    )


def _interleave_by_host(urls: list[str]) -> list[str]:
    buckets: dict[str, deque[str]] = defaultdict(deque)
    for url in sorted(urls):
        buckets[urllib.parse.urlsplit(url).netloc.lower()].append(url)
    ordered: list[str] = []
    while buckets:
        for host in list(buckets):
            ordered.append(buckets[host].popleft())
            if not buckets[host]:
                del buckets[host]
    return ordered


def check_live(scan: ScanResult, timeout: int = 15, workers: int = 10) -> list[LiveCheckItem]:
    # Group by canonical_url so trailing-slash/fragment variants are probed once.
    book_meta: dict[str, tuple[str, str | None, str | None]] = {}
    for occ in scan.occurrences:
        key = occ.canonical_url
        if key not in book_meta:
            book_meta[key] = (occ.url, None, None)
        if occ.grade == "📖" and occ.verified_date:
            rep_url, prev_rec, prev_ver = book_meta[key]
            rec = None if occ.doc_date in (None, "未见") else occ.doc_date
            ver = max(prev_ver, occ.verified_date) if prev_ver else occ.verified_date
            book_meta[key] = (rep_url, rec or prev_rec, ver)

    keys_by_rep = {v[0]: k for k, v in book_meta.items()}
    dispatch_urls = _interleave_by_host(list(keys_by_rep))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        items = list(
            pool.map(
                lambda u: probe_url(u, book_meta[keys_by_rep[u]][1], book_meta[keys_by_rep[u]][2], timeout),
                dispatch_urls,
            )
        )
    return sorted(items, key=lambda item: item.url)


def format_report(
    scan: ScanResult,
    offline_errors: list[str],
    live_items: list[LiveCheckItem] | None,
) -> str:
    unique_grades: dict[str, str] = {}
    for occ in scan.occurrences:
        unique_grades.setdefault(occ.canonical_url, occ.grade)

    book_u = sum(1 for g in unique_grades.values() if g == "📖")
    dot_u = sum(1 for g in unique_grades.values() if g == "•")
    unmarked_u = sum(1 for g in unique_grades.values() if g == "UNMARKED")

    lines = [
        "## SEO/GEO Hub Docs Health Report",
        "",
        f"- Scanned files: **{len(scan.files)}**",
        f"- Unique external URLs: **{len(unique_grades)}** (📖 {book_u} / • {dot_u} / unmarked {unmarked_u})",
        f"- Total link occurrences: **{len(scan.occurrences)}**",
        f"- Offline consistency errors: **{len(offline_errors)}**",
    ]

    def add_section(title: str, entries: list[str]) -> None:
        if entries:
            lines.extend(["", f"### {title}", *(f"- {e}" for e in entries)])

    if live_items is not None:
        broken = [i for i in live_items if i.category == "broken"]
        blocked = [i for i in live_items if i.category == "blocked"]
        redirects = [i for i in live_items if i.category == "redirect"]
        drifted = [i for i in live_items if i.drifted]
        date_checked = [i for i in live_items if i.verified_date and i.live_date]

        lines.extend(
            [
                f"- Live check: **{len(live_items) - len(broken) - len(blocked)}** OK/redirect, "
                f"**{len(blocked)}** bot-blocked/timeout, **{len(broken)}** broken",
                f"- `Last updated` verified on **{len(date_checked)}** 📖 docs; "
                f"drifted: **{len(drifted)}**",
            ]
        )

    add_section("Offline Errors", offline_errors)

    if live_items is not None:
        add_section("Broken Links (Action Required)", [f"`{i.detail}` — {i.url}" for i in broken])
        add_section(
            "`Last updated` Drift Detected",
            [
                f"baseline `{i.recorded_date or f'verified {i.verified_date}'}` -> live `{i.live_date}` — {i.url}"
                for i in drifted
            ],
        )
        add_section("Redirected URLs", [f"{i.url} -> {i.final_url}" for i in redirects])
        add_section("Bot-Blocked / Timeout (Manual Spot-Check)", [f"`{i.detail}` — {i.url}" for i in blocked])

    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate seo-geo-hub docs links and date drift.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--live", action="store_true", help="Probe live HTTP status and Last updated dates")
    parser.add_argument("--fail-on-drift", action="store_true", help="Exit non-zero if Last updated drift is detected")
    parser.add_argument("--timeout", type=int, default=15, help="Per-request HTTP timeout in seconds")
    parser.add_argument("--workers", type=int, default=10, help="Concurrent HTTP workers")
    parser.add_argument("--summary-file", help="Optional path to append Markdown summary (e.g. GITHUB_STEP_SUMMARY)")
    args = parser.parse_args(argv)

    scan = scan_repo(os.path.abspath(args.root))
    offline_errors = check_offline(scan)
    live_items = check_live(scan, timeout=args.timeout, workers=args.workers) if args.live else None
    report = format_report(scan, offline_errors, live_items)

    print(report, end="")
    if args.summary_file:
        with open(args.summary_file, "a", encoding="utf-8") as fh:
            fh.write(report)

    has_broken = bool(live_items and any(i.category == "broken" for i in live_items))
    has_drift = bool(args.fail_on_drift and live_items and any(i.drifted for i in live_items))
    return 1 if (offline_errors or has_broken or has_drift) else 0


if __name__ == "__main__":
    sys.exit(main())
