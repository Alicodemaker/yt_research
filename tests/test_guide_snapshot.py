import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
spec = importlib.util.spec_from_file_location("guide_snapshot", TOOLS / "guide_snapshot.py")
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)


def rt(text, href=None, **annotations):
    return {"plain_text": text, "href": href, "annotations": annotations}


def block(kind, *parts, children=None, block_id="b", **extra):
    b = {"id": block_id, "type": kind, kind: {"rich_text": list(parts), **extra},
         "has_children": bool(children)}
    if children is not None:
        b["_children"] = children
    return b


def test_inline_formatting_and_links():
    assert gs.inline([rt("Use "), rt("Astro", bold=True), rt(" or "), rt("npm i", code=True),
                      rt(" docs", href="https://x.dev")]) == "Use **Astro** or `npm i` [docs](https://x.dev)"


def test_bold_keeps_surrounding_spaces_outside_the_markers():
    assert gs.inline([rt("a"), rt(" bold ", bold=True), rt("b")]) == "a **bold** b"


def test_toggles_nest_as_indented_lists():
    page = [block("toggle", rt("🎨 5 · Design"), children=[
        block("bulleted_list_item", rt("one"), children=[block("paragraph", rt("deeper"))]),
        block("numbered_list_item", rt("first")), block("numbered_list_item", rt("second"))])]
    assert gs.render(page) == ["- ▸ 🎨 5 · Design", "  - one", "    deeper", "  1. first", "  2. second"]


def test_numbering_restarts_after_another_block():
    page = [block("numbered_list_item", rt("a")), block("paragraph", rt("x")),
            block("numbered_list_item", rt("b"))]
    assert gs.render(page) == ["1. a", "x", "1. b"]


def test_tables_get_a_header_row():
    row = lambda *cells: {"type": "table_row", "table_row": {"cells": [[rt(c)] for c in cells]}}
    page = [{"id": "t", "type": "table", "table": {}, "_children": [row("Date", "What"), row("1 Dec", "a|b")]}]
    assert gs.render(page) == ["| Date | What |", "| --- | --- |", "| 1 Dec | a\\|b |"]


def test_code_callout_todo_and_databases():
    page = [block("code", rt("line1\nline2"), language="bash"),
            block("callout", rt("Goal"), icon={"emoji": "🎯"}),
            block("to_do", rt("done"), checked=True),
            {"id": "d", "type": "child_database", "child_database": {"title": "🎬 YT videos"}}]
    assert gs.render(page) == ["```bash", "line1", "line2", "```", "> 🎯 Goal", "- [x] done",
                               "[Database: 🎬 YT videos (not exported)]"]


def test_unknown_blocks_leave_a_placeholder():
    assert gs.render([{"id": "x", "type": "ai_block", "ai_block": {}}]) == ["[ai_block block not exported]"]


def test_tree_fetches_children_but_not_child_pages():
    calls = []
    pages = {"root": [{"id": "a", "type": "toggle", "has_children": True},
                      {"id": "p", "type": "child_page", "has_children": True}],
             "a": [{"id": "c", "type": "paragraph", "has_children": False}]}

    def fake(method, path, body=None):
        calls.append(path)
        return {"results": pages[path.split("/")[2]], "has_more": False}

    result = gs.tree("root", fake)
    assert result[0]["_children"][0]["id"] == "c"
    assert "_children" not in result[1]
    assert len(calls) == 2


def test_document_header_uses_notions_edit_time():
    doc = gs.document("Build with AI", "2026-12-04T11:45:00.000Z", [block("paragraph", rt("hi"))])
    assert doc.splitlines()[0].startswith('<!-- Notion page "Build with AI", last edited 2026-12-04T11:45:00.000Z.')
    assert doc.endswith("# Build with AI\n\nhi\n")
