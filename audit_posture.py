#!/usr/bin/env python3
"""
kali-web-posture-audit
Zero-dependency CLI to inspect HTTP security headers, HTTPS transport posture,
and search/AI-crawler robots.txt directives on any public domain.

Author: Reza Razm (https://rezarazm.com/)
License: MIT
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

REQUIRED_HEADERS = (
    "strict-transport-security",
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
    "content-security-policy",
)

CRAWLERS = (
    "Googlebot",
    "Bingbot",
    "OAI-SearchBot",
    "Claude-SearchBot",
    "PerplexityBot",
)


def fetch_headers(url: str, timeout: int) -> dict:
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "kali-web-posture-audit/1.0 (+https://rezarazm.com/)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            return {
                "url": resp.geturl(),
                "status": resp.status,
                "headers": {h: hdrs.get(h) for h in REQUIRED_HEADERS},
            }
    except urllib.error.HTTPError as exc:
        hdrs = {k.lower(): v for k, v in exc.headers.items()}
        return {
            "url": url,
            "status": exc.code,
            "headers": {h: hdrs.get(h) for h in REQUIRED_HEADERS},
        }


def fetch_robots(origin: str, timeout: int) -> dict:
    robots_url = f"{origin.rstrip('/')}/robots.txt"
    req = urllib.request.Request(
        robots_url,
        headers={"User-Agent": "kali-web-posture-audit/1.0 (+https://rezarazm.com/)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            lower = body.lower()
            sitemaps = [
                line.split(":", 1)[1].strip()
                for line in body.splitlines()
                if line.lower().startswith("sitemap:")
            ]
            named_bots = {bot: (bot.lower() in lower) for bot in CRAWLERS}
            return {
                "url": robots_url,
                "status": resp.status,
                "sitemaps": sitemaps,
                "explicit_bot_mentions": named_bots,
            }
    except Exception as exc:
        return {"url": robots_url, "error": str(exc)}


def normalize_url(target: str) -> str:
    if not target.startswith(("http://", "https://")):
        return f"https://{target}"
    return target


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect HTTP security headers and robots.txt posture on a target URL."
    )
    parser.add_argument("target", help="Domain or URL to inspect (e.g. rezarazm.com)")
    parser.add_argument("--timeout", type=int, default=10, help="Socket timeout in seconds")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    url = normalize_url(args.target)
    parsed = urllib.parse.urlparse(url)
    origin = f"{parsed.scheme}://{parsed.netloc}"

    header_report = fetch_headers(url, args.timeout)
    robots_report = fetch_robots(origin, args.timeout)
    result = {"target": url, "http": header_report, "robots": robots_report}

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print(f"Target : {header_report['url']} (HTTP {header_report['status']})")
    print("\nSecurity Headers:")
    for name, value in header_report["headers"].items():
        state = "OK" if value else "MISSING"
        print(f"  [{state:7}] {name}: {value or '-'}")

    print(f"\nRobots ({robots_report.get('url')}):")
    if "error" in robots_report:
        print(f"  Error: {robots_report['error']}")
    else:
        print(f"  HTTP {robots_report['status']} | Sitemaps: {len(robots_report['sitemaps'])}")
        for sm in robots_report["sitemaps"]:
            print(f"    - {sm}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
