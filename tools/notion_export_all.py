"""One-time export for the move off Notion.

Saves every 🎬 YT videos row (any Status) as videos/<video id>.md, with front matter and the
transcript, and every 📚 Docs row as one section of guide/sources.md. Read-only.

    NOTION_TOKEN=... python3 tools/notion_export_all.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guide_snapshot  # noqa: E402
import notion_api  # noqa: E402
import yt_export  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VIDEOS_DB = yt_export.DATABASE_ID
DOCS_DB = "4250409facda81a6a718cc377ff8b1f8"   # 📚 Docs


# ---------- pure logic (tested offline) ----------

def prop_text(prop):
    """Any Notion property as plain text."""
    kind = prop["type"]
    value = prop.get(kind)
    if value is None:
        return ""
    if kind in ("title", "rich_text"):
        return notion_api.plain(value)
    if kind in ("select", "status"):
        return value.get("name", "")
    if kind == "multi_select":
        return ", ".join(v["name"] for v in value)
    if kind == "date":
        return value.get("start") or ""
    if kind == "checkbox":
        return "yes" if value else "no"
    if kind in ("created_time", "last_edited_time"):
        return value[:10]
    if kind == "formula":
        return str(value.get(value.get("type"), "") or "")
    if kind == "relation":
        return ", ".join(v["id"] for v in value)
    if kind == "people":
        return ", ".join(v.get("name", "") for v in value)
    return str(value)


def quote(text):
    """A YAML-safe double-quoted string."""
    return json.dumps(text, ensure_ascii=False)


def video_file(row, blocks):
    """(file name, text) for one 🎬 YT videos row."""
    props = row["properties"]
    title = prop_text(props["Name"])
    link = props["Link"].get("url") or ""
    vid = yt_export.video_id(link)
    if vid:
        link = f"https://www.youtube.com/watch?v={vid}"
    status = prop_text(props["Status"]) if "Status" in props else ""
    note = prop_text(props["Note"]) if "Note" in props else ""
    head = ["---", f"title: {quote(title)}", f"link: {link}", f"status: {status}", f"note: {quote(note)}",
            f"added: {row['created_time'][:10]}", "---", ""]
    body = yt_export.transcript(blocks)
    return f"{vid or row['id'].replace('-', '')}.md", "\n".join(head) + "\n" + (body + "\n" if body else "")


def sources_doc(rows):
    """guide/sources.md from (row, body lines) pairs."""
    out = ["# 📚 Docs: official sources", "",
           "Official sources behind the guide. They outrank YouTube. A source last checked more than "
           "90 days ago is due for a recheck.", ""]
    for row, body in rows:
        props = row["properties"]
        name = next((prop_text(p) for p in props.values() if p["type"] == "title"), "Untitled")
        out += [f"## {name}", ""]
        for key, prop in props.items():
            if prop["type"] == "title":
                continue
            text = prop_text(prop)
            if text:
                out.append(f"- **{key}:** {text}")
        if body:
            out += [""] + body
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------- Notion ----------

def main(call=notion_api.api):
    folder = ROOT / "videos"
    folder.mkdir(exist_ok=True)
    rows = notion_api.query(VIDEOS_DB, None, call)
    seen = {}
    for row in sorted(rows, key=lambda r: r["created_time"]):
        name, text = video_file(row, notion_api.children(row["id"], call))
        if name in seen:
            print(f"duplicate {name}: kept the older row")
            continue
        seen[name] = True
        (folder / name).write_text(text, encoding="utf-8")
    print(f"videos: {len(seen)} files from {len(rows)} rows")

    docs = notion_api.query(DOCS_DB, None, call)
    docs.sort(key=lambda r: r["created_time"])
    pairs = [(r, guide_snapshot.render(guide_snapshot.tree(r["id"], call))) for r in docs]
    (ROOT / "guide").mkdir(exist_ok=True)
    (ROOT / "guide" / "sources.md").write_text(sources_doc(pairs), encoding="utf-8")
    print(f"sources: {len(docs)} rows")


if __name__ == "__main__":
    try:
        main()
    except notion_api.NotionError as e:
        sys.exit(str(e))
