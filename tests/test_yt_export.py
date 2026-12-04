import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
spec = importlib.util.spec_from_file_location("yt_export", TOOLS / "yt_export.py")
ye = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ye)


def rt(text):
    return {"plain_text": text}


def row(page_id, title, link):
    return {"id": page_id, "url": f"https://app.notion.com/p/{page_id}", "created_time": "2026-12-04T10:00:00.000Z",
            "properties": {"Name": {"title": [rt(title)]}, "Link": {"url": link}}}


CODE = [{"type": "code", "code": {"rich_text": [rt("Hello "), rt("world.")]}},
        {"type": "code", "code": {"rich_text": [rt(" More.")]}}]


def test_transcript_joins_the_code_blocks():
    assert ye.transcript(CODE) == "Hello world. More."


def test_transcript_falls_back_to_plain_text():
    blocks = [{"type": "paragraph", "paragraph": {"rich_text": [rt("pasted by hand")]}},
              {"type": "divider", "divider": {}}]
    assert ye.transcript(blocks) == "pasted by hand"


def test_file_is_named_by_video_id_and_has_a_header():
    name, text = ye.file_for(row("p1", "My video", "https://www.youtube.com/watch?v=3T5SZjlj2vI"), CODE)
    assert name == "3T5SZjlj2vI.txt"
    assert text == ("Title: My video\nURL: https://www.youtube.com/watch?v=3T5SZjlj2vI\n"
                    "Notion: https://app.notion.com/p/p1\nAdded: 2026-12-04\n\nHello world. More.\n")


def test_row_without_a_link_uses_the_page_id():
    assert ye.file_for(row("ab-cd", "No link", None), [])[0] == "abcd.txt"


def test_sync_writes_changes_and_removes_filed_videos(tmp_path):
    (tmp_path / "old.txt").write_text("filed already", encoding="utf-8")
    (tmp_path / "same.txt").write_text("same\n", encoding="utf-8")
    assert ye.sync(tmp_path, {"same.txt": "same\n", "new.txt": "new\n"}) == (1, 1)
    assert sorted(p.name for p in tmp_path.iterdir()) == ["new.txt", "same.txt"]


def test_main_queries_only_new_rows(tmp_path, capsys):
    calls = []

    def fake(method, path, body=None):
        calls.append((method, path, body))
        if path.endswith("/query"):
            return {"results": [row("p1", "A", "https://youtu.be/AAAAAAAAAAA")], "has_more": False}
        return {"results": CODE, "has_more": False}

    ye.main([str(tmp_path)], fake)
    assert calls[0][2]["filter"] == {"property": "Status", "select": {"equals": "New"}}
    assert (tmp_path / "AAAAAAAAAAA.txt").exists()
    assert "1 New videos (1 written, 0 removed)" in capsys.readouterr().out
