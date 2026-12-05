"""One-time: save the title of every Notion page the guide still links to, as notion_titles.json."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import notion_api  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ids = sorted({m for f in (ROOT / "guide").rglob("*.md")
              for m in re.findall(r"app\.notion\.com/p/([0-9a-f]{32})", f.read_text(encoding="utf-8"))})
titles = {}
for page_id in ids:
    try:
        page = notion_api.api("GET", f"/pages/{page_id}")
    except notion_api.NotionError as e:
        titles[page_id] = {"error": str(e)[:100]}
        continue
    props = page["properties"]
    title = next((notion_api.plain(p["title"]) for p in props.values() if p["type"] == "title"), "")
    parent = page.get("parent", {}).get("database_id", "")
    titles[page_id] = {"title": title, "database": parent}
(ROOT / "notion_titles.json").write_text(json.dumps(titles, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(titles)} titles")
