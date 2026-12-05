"""Small read-only Notion API helper shared by guide_snapshot.py and yt_export.py.

Reads the integration secret from NOTION_TOKEN. Standard library only.
"""
import json
import os
import time
import urllib.error
import urllib.request

NOTION = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"
RETRIES = 5


class NotionError(Exception):
    pass


def api(method, path, body=None, sleep=time.sleep):
    """One Notion call. Retries when Notion says "slow down" (429) or has a hiccup (5xx)."""
    token = os.environ.get("NOTION_TOKEN")
    if not token:
        raise NotionError("NOTION_TOKEN is not set. Add it as a repository secret (or an environment variable).")
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(RETRIES):
        request = urllib.request.Request(
            NOTION + path, method=method, data=data,
            headers={"Authorization": f"Bearer {token}", "Notion-Version": NOTION_VERSION,
                     "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as e:
            if e.code == 401:
                raise NotionError("Notion rejected NOTION_TOKEN. Copy the integration secret again.")
            if e.code == 404:
                raise NotionError(f"Not found: {path}. Share that page or database with the integration "
                                  "(⋯ → Connections).")
            if (e.code == 429 or e.code >= 500) and attempt < RETRIES - 1:
                sleep(float(e.headers.get("Retry-After") or 2 ** attempt))
                continue
            raise NotionError(f"Notion error {e.code}: {e.read().decode(errors='replace')[:300]}")
        except urllib.error.URLError as e:
            if attempt < RETRIES - 1:
                sleep(2 ** attempt)
                continue
            raise NotionError(f"Can't reach Notion: {e.reason}")


def children(block_id, call=api):
    """Every child block of a page or block, across all result pages."""
    out, cursor = [], None
    while True:
        path = f"/blocks/{block_id}/children?page_size=100" + (f"&start_cursor={cursor}" if cursor else "")
        reply = call("GET", path)
        out += reply["results"]
        if not reply.get("has_more"):
            return out
        cursor = reply["next_cursor"]


def query(database_id, filter_, call=api):
    """Every row of a database that matches the filter."""
    out, body = [], {"page_size": 100, **({"filter": filter_} if filter_ else {})}
    while True:
        reply = call("POST", f"/databases/{database_id}/query", body)
        out += reply["results"]
        if not reply.get("has_more"):
            return out
        body = {**body, "start_cursor": reply["next_cursor"]}


def plain(rich_text):
    """The plain text of a rich-text list."""
    return "".join(part.get("plain_text", "") for part in rich_text)
