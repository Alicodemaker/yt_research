"""Save the Notion "Build with AI" page as Markdown in docs/guide.md.

Sessions and Sonnet workers search this file instead of fetching the page through the
Notion MCP (one fetch is ~381k characters). Read-only: nothing is written to Notion.

    NOTION_TOKEN=... python3 tools/guide_snapshot.py [output path]

The first line records when the page was last edited in Notion, so a session can tell
whether the copy is current. The file is only rewritten when the content changed.
Child pages and databases are not exported (one placeholder line each).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import notion_api  # noqa: E402

PAGE_ID = "3e40409facda80eba1c8ed72632ddf8b"   # Build with AI
OUT = Path(__file__).resolve().parent.parent / "docs" / "guide.md"
NO_RECURSE = {"child_page", "child_database"}
SKIP = {"table_of_contents", "breadcrumb", "unsupported"}


# ---------- pure rendering (tested offline) ----------

def inline(rich_text):
    """Notion rich text as Markdown: bold, italic, strikethrough, code and links."""
    out = []
    for part in rich_text:
        text = part.get("plain_text", "")
        if not text:
            continue
        a = part.get("annotations", {})
        core = text.strip()
        if core:
            if a.get("code"):
                core = f"`{core}`"
            if a.get("bold"):
                core = f"**{core}**"
            if a.get("italic"):
                core = f"*{core}*"
            if a.get("strikethrough"):
                core = f"~~{core}~~"
            href = part.get("href")
            if href:
                core = f"[{core}]({href})"
            lead = text[:len(text) - len(text.lstrip())]
            trail = text[len(text.rstrip()):]
            text = lead + core + trail
        out.append(text)
    return "".join(out)


def render(blocks, depth=0):
    """Blocks (each with an optional "_children" list) as Markdown lines."""
    pad, lines, number = "  " * depth, [], 0
    for block in blocks:
        kind = block["type"]
        data = block.get(kind, {})
        kids = block.get("_children", [])
        number = number + 1 if kind == "numbered_list_item" else 0
        text = inline(data.get("rich_text", []))
        if kind in SKIP:
            continue
        if kind == "paragraph":
            lines.append(pad + text)
            lines += render(kids, depth + 1)
        elif kind in ("heading_1", "heading_2", "heading_3"):
            lines += ["", pad + "#" * (int(kind[-1]) + 1) + " " + text]
            lines += render(kids, depth)
        elif kind == "bulleted_list_item":
            lines.append(f"{pad}- {text}")
            lines += render(kids, depth + 1)
        elif kind == "numbered_list_item":
            lines.append(f"{pad}{number}. {text}")
            lines += render(kids, depth + 1)
        elif kind == "to_do":
            lines.append(f"{pad}- [{'x' if data.get('checked') else ' '}] {text}")
            lines += render(kids, depth + 1)
        elif kind == "toggle":
            lines.append(f"{pad}- ▸ {text}")
            lines += render(kids, depth + 1)
        elif kind == "callout":
            icon = (data.get("icon") or {}).get("emoji", "")
            lines.append(f"{pad}> {icon} {text}".rstrip())
            lines += render(kids, depth + 1)
        elif kind == "quote":
            lines.append(f"{pad}> {text}")
            lines += render(kids, depth + 1)
        elif kind == "code":
            body = notion_api.plain(data.get("rich_text", []))
            lines += [f"{pad}```{data.get('language', '')}"] + [pad + l for l in body.split("\n")] + [pad + "```"]
        elif kind == "equation":
            lines.append(f"{pad}$${data.get('expression', '')}$$")
        elif kind == "divider":
            lines.append(pad + "---")
        elif kind == "table":
            rows = [[inline(cell).replace("|", "\\|").replace("\n", " ") for cell in r["table_row"]["cells"]]
                    for r in kids if r["type"] == "table_row"]
            for i, row in enumerate(rows):
                lines.append(pad + "| " + " | ".join(row) + " |")
                if i == 0:
                    lines.append(pad + "|" + " --- |" * len(row))
        elif kind == "child_page":
            lines.append(f"{pad}[Child page: {data.get('title', '')} (not exported)]")
        elif kind == "child_database":
            lines.append(f"{pad}[Database: {data.get('title', '')} (not exported)]")
        elif kind in ("bookmark", "embed", "link_preview"):
            lines.append(f"{pad}{data.get('url', '')}")
        elif kind in ("image", "video", "file", "pdf", "audio"):
            caption = inline(data.get("caption", []))
            lines.append(f"{pad}[{kind}{': ' + caption if caption else ''}]")
        elif kind in ("column_list", "column", "synced_block", "template"):
            lines += render(kids, depth)
        elif kind == "link_to_page":
            lines.append(f"{pad}[Link to another page]")
        else:
            lines.append(f"{pad}[{kind} block not exported]")
            lines += render(kids, depth + 1)
    return lines


def document(title, last_edited, blocks):
    head = (f"<!-- Notion page \"{title}\", last edited {last_edited}. Made by tools/guide_snapshot.py; "
            "don't edit by hand. -->")
    body = "\n".join(render(blocks)).strip("\n")
    return f"{head}\n# {title}\n\n{body}\n"


# ---------- Notion ----------

def tree(block_id, call=notion_api.api):
    """The page's blocks with their children attached as "_children"."""
    blocks = notion_api.children(block_id, call)
    for block in blocks:
        if block.get("has_children") and block["type"] not in NO_RECURSE:
            block["_children"] = tree(block["id"], call)
    return blocks


def main(argv):
    out = Path(argv[0]) if argv else OUT
    page = notion_api.api("GET", f"/pages/{PAGE_ID}")
    title = next((notion_api.plain(p["title"]) for p in page["properties"].values() if p["type"] == "title"),
                 "Build with AI")
    text = document(title, page["last_edited_time"], tree(PAGE_ID))
    if out.exists() and out.read_text(encoding="utf-8") == text:
        print(f"{out.name}: unchanged")
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"{out.name}: saved ({len(text):,} characters)")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except notion_api.NotionError as e:
        sys.exit(str(e))
