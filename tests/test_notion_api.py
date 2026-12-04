import importlib.util
import io
import sys
import urllib.error
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
spec = importlib.util.spec_from_file_location("notion_api", TOOLS / "notion_api.py")
na = importlib.util.module_from_spec(spec)
sys.modules["notion_api"] = na
spec.loader.exec_module(na)


class Paged:
    """A fake Notion that returns its results two per page."""

    def __init__(self, items):
        self.items, self.calls = items, []

    def __call__(self, method, path, body=None):
        self.calls.append((method, path, body))
        start = int((body or {}).get("start_cursor") or (path.split("start_cursor=")[1] if "start_cursor=" in path else 0))
        page = self.items[start:start + 2]
        more = start + 2 < len(self.items)
        return {"results": page, "has_more": more, "next_cursor": str(start + 2) if more else None}


def test_children_follows_every_page():
    fake = Paged(list(range(5)))
    assert na.children("abc", fake) == [0, 1, 2, 3, 4]
    assert [c[1] for c in fake.calls] == ["/blocks/abc/children?page_size=100",
                                          "/blocks/abc/children?page_size=100&start_cursor=2",
                                          "/blocks/abc/children?page_size=100&start_cursor=4"]


def test_query_follows_every_page_and_keeps_the_filter():
    fake = Paged(list(range(3)))
    assert na.query("db", {"x": 1}, fake) == [0, 1, 2]
    assert all(c[2]["filter"] == {"x": 1} for c in fake.calls)
    assert fake.calls[1][2]["start_cursor"] == "2"


def test_plain_joins_rich_text():
    assert na.plain([{"plain_text": "a"}, {"plain_text": "b"}]) == "ab"


def http_error(code, retry_after=None):
    headers = {"Retry-After": retry_after} if retry_after else {}
    return urllib.error.HTTPError("u", code, "x", headers, io.BytesIO(b"body"))


def test_missing_token_is_a_clear_error(monkeypatch):
    monkeypatch.delenv("NOTION_TOKEN", raising=False)
    with pytest.raises(na.NotionError, match="NOTION_TOKEN is not set"):
        na.api("GET", "/x")


def test_retries_when_rate_limited_then_succeeds(monkeypatch):
    monkeypatch.setenv("NOTION_TOKEN", "t")
    replies = [http_error(429, "1"), io.BytesIO(b'{"ok": true}')]

    def fake_open(request, timeout):
        reply = replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setattr(na.urllib.request, "urlopen", fake_open)
    waits = []
    assert na.api("GET", "/x", sleep=waits.append) == {"ok": True}
    assert waits == [1.0]


@pytest.mark.parametrize("code,message", [(401, "rejected NOTION_TOKEN"), (404, "Connections")])
def test_auth_and_sharing_errors_explain_the_fix(monkeypatch, code, message):
    monkeypatch.setenv("NOTION_TOKEN", "t")

    def fake_open(request, timeout):
        raise http_error(code)

    monkeypatch.setattr(na.urllib.request, "urlopen", fake_open)
    with pytest.raises(na.NotionError, match=message):
        na.api("GET", "/x", sleep=lambda s: None)
