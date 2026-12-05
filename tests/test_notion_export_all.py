import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
spec = importlib.util.spec_from_file_location("notion_export_all", TOOLS / "notion_export_all.py")
ne = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ne)


def rt(text):
    return [{"plain_text": text}]


def test_video_file_has_front_matter_and_transcript():
    row = {"id": "p-1", "created_time": "2026-12-01T10:00:00.000Z", "properties": {
        "Name": {"type": "title", "title": rt('Say "hi" 🎬')},
        "Link": {"type": "url", "url": "https://youtu.be/3T5SZjlj2vI?t=5"},
        "Status": {"type": "select", "select": {"name": "On hold"}},
        "Note": {"type": "rich_text", "rich_text": rt("too basic")}}}
    blocks = [{"type": "code", "code": {"rich_text": rt("Hello.")}}]
    name, text = ne.video_file(row, blocks)
    assert name == "3T5SZjlj2vI.md"
    assert text == ('---\ntitle: "Say \\"hi\\" 🎬"\nlink: https://www.youtube.com/watch?v=3T5SZjlj2vI\n'
                    'status: On hold\nnote: "too basic"\nadded: 2026-12-01\n---\n\nHello.\n')


def test_sources_doc_lists_properties_and_body():
    row = {"properties": {"Name": {"type": "title", "title": rt("WCAG 2.2")},
                          "Status": {"type": "select", "select": {"name": "Verified"}},
                          "Last checked": {"type": "date", "date": {"start": "2026-11-26"}},
                          "Empty": {"type": "rich_text", "rich_text": []}}}
    doc = ne.sources_doc([(row, ["- Contrast 4.5:1"])])
    assert "## WCAG 2.2\n\n- **Status:** Verified\n- **Last checked:** 2026-11-26\n\n- Contrast 4.5:1\n" in doc
    assert "Empty" not in doc
