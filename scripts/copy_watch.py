"""Weekly copy watch: search public GitHub code for copies of redchupa's projects.

Looks for provenance markers (rk-…-redchupa) and distinctive strings from code
that talks to third-party servers, ignores redchupa's own repositories, and
writes a Markdown report. Run by .github/workflows/copy-watch.yml.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

OWN = {"redchupa", "ng410808-max"}
IGNORE_REPOS = {"hacs/default", "home-assistant/brands"}  # listings, not copies
QUERIES = {
    "credit link to redchupa": '"github.com/redchupa"',
    "provenance marker": '"Provenance marker (used to identify copies)"',
    "Kidsnote client (pagination)": '"Kidsnote returned an unexpected pagination token"',
    "Kidsnote client (bare continuation)": '"bare continuation is passed as page"',
    "Kidsnote pacing": '"Pace all outgoing Kidsnote and attachment requests"',
    "Kidsnote login (second factors)": '"second-factors" kidsnote sessionid',
    "Kidsnote fetch (live API note)": '"Confirmed against the live API on 2026-05-13"',
    "DH Lottery login guard": '"dhl45:" credential_fingerprint',
    "DH Lottery login gap": "MIN_LOGIN_GAP MAX_LOGINS_PER_HOUR CRED_BACKOFF",
    "YouTube cookie rotation": "COOKIE_ROTATE_INTERVAL ROTATE_PAGE_URL SAPISIDHASH",
    "KR component pacing": '"Outbound request pacing shared by all integration entries"',
}


def search(q: str, token: str) -> list[dict]:
    """Code search with back-off: honors Retry-After / rate-limit reset on 403/429."""
    for attempt in range(4):
        try:
            return _search_once(q, token)
        except urllib.error.HTTPError as err:
            if err.code not in (403, 429) or attempt == 3:
                raise
            wait = err.headers.get("Retry-After")
            reset = err.headers.get("X-RateLimit-Reset")
            if wait and wait.isdigit():
                delay = int(wait)
            elif reset and reset.isdigit():
                delay = max(5, int(reset) - int(time.time()) + 2)
            else:
                delay = 60 * (attempt + 1)
            time.sleep(min(delay, 180))
    return []


def _search_once(q: str, token: str) -> list[dict]:
    url = "https://api.github.com/search/code?" + urllib.parse.urlencode({"q": q, "per_page": 100})
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "copy-watch",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp).get("items", [])


def main() -> int:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
    if not token:
        print("GH_TOKEN is required", file=sys.stderr)
        return 2
    found: dict[str, set[str]] = {}
    errors = []
    for label, q in QUERIES.items():
        try:
            items = search(q, token)
        except Exception as err:  # noqa: BLE001
            errors.append(f"- {label}: {err}")
            items = []
        for it in items:
            repo = it.get("repository", {})
            owner = (repo.get("owner") or {}).get("login", "")
            if owner.lower() in OWN or repo.get("fork"):
                continue
            key = repo.get("full_name", "?")
            if key in IGNORE_REPOS:
                continue
            found.setdefault(key, set()).add(f"{label}: [{it.get('path')}]({it.get('html_url')})")
        time.sleep(10)  # code search allows ~10 requests per minute
    lines = ["# Copy watch report", ""]
    if found:
        lines.append(f"Possible copies in **{len(found)}** repositories outside redchupa's account:")
        lines.append("")
        for repo in sorted(found):
            lines.append(f"### [{repo}](https://github.com/{repo})")
            lines += [f"- {h}" for h in sorted(found[repo])]
            lines.append("")
    else:
        lines.append("No copies found this week.")
    if errors:
        lines += ["", "Search errors:", *errors]
    report = "\n".join(lines) + "\n"
    with open(os.environ.get("REPORT_PATH", "copy-watch-report.md"), "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"found={len(found)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
