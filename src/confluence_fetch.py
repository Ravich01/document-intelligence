#!/usr/bin/env python3
"""Fetch Confluence folder pages and route them into 01-samples/."""

import argparse
import base64
import html
import os
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

from grammar_reports import propagate_to_draftbase, sync_sample_inventory  # noqa: E402


class TextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        text = re.sub(r"\s+", " ", data).strip()
        if text:
            self.parts.append(text)


def route(title: str) -> tuple[Path, str]:
    """Pick the 01-samples/feed-* folder and file name for a Confluence page title."""
    title_lower = title.lower()
    samples = REPO / "01-samples"
    if "pmm" in title_lower or "script" in title_lower:
        # PMM meeting scripts live in feed-pmm-scripts, whatever product module they cover.
        safe = re.sub(r"[^a-z0-9]+", "-", title_lower).strip("-")
        return samples / "feed-pmm-scripts", f"{safe}.md"
    if "customer" in title_lower:
        return samples / "feed-customer-support", "customer-support-ticket-escalation.md"
    if "finance" in title_lower:
        return samples / "feed-finance", "finance-month-end-reconciliation.md"
    if "supply" in title_lower:
        return samples / "feed-supply-chain", "supply-chain-low-stock-reorder.txt"
    if "admin" in title_lower:
        return samples / "feed-admin", "admin-sso-configuration.txt"
    if "retail" in title_lower:
        # The retail PMM script already lives in feed-pmm-scripts; keep it there.
        return samples / "feed-pmm-scripts", "retail-pos-sync-marketing.txt"
    safe = re.sub(r"[^a-z0-9]+", "-", title_lower).strip("-")
    return samples / "feed-general", f"{safe}.md"


def fetch_pages(site: str, folder_id: str) -> list[dict]:
    email = os.getenv("ATLASSIAN_EMAIL")
    token = os.getenv("ATLASSIAN_API_TOKEN")
    if not email or not token:
        raise RuntimeError("Set ATLASSIAN_EMAIL and ATLASSIAN_API_TOKEN")

    query = urllib.parse.urlencode({
        "cql": f"parent={folder_id}",
        "limit": 250,
        "expand": "body.storage",
    })
    url = f"{site.rstrip('/')}/wiki/rest/api/content/search?{query}"
    request = urllib.request.Request(url)
    credentials = base64.b64encode(f"{email}:{token}".encode()).decode()
    request.add_header("Authorization", f"Basic {credentials}")
    request.add_header("Accept", "application/json")

    with urllib.request.urlopen(request) as response:
        payload = __import__("json").loads(response.read().decode("utf-8"))
    return payload.get("results", [])


def plain_text(storage: str) -> str:
    parser = TextParser()
    parser.feed(html.unescape(storage))
    return "\n".join(parser.parts).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()

    match = re.search(r"/folder/(\d+)", args.url)
    if not match:
        raise SystemExit("The URL must include /folder/<folder-id>")
    folder_id = match.group(1)
    site = args.url.split("/wiki/", 1)[0]

    pages = fetch_pages(site, folder_id)
    for page in pages:
        title = page.get("title", "")
        storage = page.get("body", {}).get("storage", {}).get("value", "")
        if not title or not storage:
            continue
        folder, filename = route(title)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / filename).write_text(plain_text(storage), encoding="utf-8")
        print(folder / filename)

    sync_sample_inventory()
    propagate_to_draftbase()

    if args.refresh:
        import subprocess
        subprocess.run([sys.executable, str(REPO / "src" / "refresh_outputs.py"), "--force"], check=True)


if __name__ == "__main__":
    main()
