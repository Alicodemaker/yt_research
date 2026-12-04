"""Save every 🎬 YT videos row with Status "New" as inbox/<video id>.txt.

Filing workers read these plain files instead of fetching each video page through the
Notion MCP. inbox/ mirrors the New rows: a file is removed once its video is no longer
New. Read-only: nothing is written to Notion.

    NOTION_TOKEN=... python3 tools/yt_export.py [inbox folder]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import notion_api  # noqa: E402

DATABASE_ID = "4210409facda81eb8947d0eec51e254d"   # 🎬 YT videos
INBOX = Path(__file__).resolve().parent.parent / "inbox"
NEW = {"property": "Status", "select": {"equals": "New"}}


# ---------- pure logic (tested offline) ----------

def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/|embed/)([\w-]{11})", url or "")
    return m.group(1) if m else None


def transcript(blocks):
    """The transcript: the page's code blocks (how yt_notion.py files it), else its plain text."""
    code = [notion_api.plain(b["code"]["rich_text"]) for b in blocks if b["type"] == "code"]
    if code:
        return "".join(code).strip()
    texts = [notion_api.plain(b[b["type"]].get("rich_text", [])) for b in blocks if "rich_text" in b.get(b["type"], {})]
    return "\n".join(t for t in texts if t).strip()


def file_for(row, blocks):
    """(file name, file text) for one database row."""
    props = row["properties"]
    title = notion_api.plain(props["Name"]["title"])
    link = props["Link"]["url"] or ""
    name = video_id(link) or row["id"].replace("-", "")
    text = f"Title: {title}\nURL: {link}\nNotion: {row['url']}\nAdded: {row['created_time'][:10]}\n\n{transcript(blocks)}\n"
    return f"{name}.txt", text


def sync(folder, files):
    """Write the files that changed and remove the ones no longer wanted. Returns (written, removed)."""
    folder.mkdir(parents=True, exist_ok=True)
    written = 0
    for name, text in files.items():
        path = folder / name
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            written += 1
    stale = [p for p in folder.glob("*.txt") if p.name not in files]
    for p in stale:
        p.unlink()
    return written, len(stale)


# ---------- Notion ----------

def main(argv, call=notion_api.api):
    folder = Path(argv[0]) if argv else INBOX
    rows = notion_api.query(DATABASE_ID, NEW, call)
    files = dict(file_for(row, notion_api.children(row["id"], call)) for row in rows)
    written, removed = sync(folder, files)
    print(f"inbox: {len(files)} New videos ({written} written, {removed} removed)")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except notion_api.NotionError as e:
        sys.exit(str(e))
