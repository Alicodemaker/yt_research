import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
spec = importlib.util.spec_from_file_location("split_guide", TOOLS / "split_guide.py")
sg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sg)

GUIDE = """<!-- Notion page "Build with AI", last edited 2026-12-04. -->
# Build with AI

- ▸ Readme
  > How this page works
#### 📝 Guide changelog
| Date | What |
| --- | --- |
| 2026-12-04 | 48 videos |
#### 🧭 Ultimate workflow guide
> How to use this guide
- ▸ 🎨 **5 · Design & UI**
  - Use a design system.
    - nested point
- ▸ 🔍 **9 · Code review** (always)
  See [📚 Docs](https://app.notion.com/p/4250409facda81a6a718cc377ff8b1f8).
#### 🎓 Teaching path
- ▸ 🟢 **Phase 0–1 · Foundations**
  Week 1.
#### 🛠️ Projects
- ▸ ⚡ **Connectric website redesign** · Active
  Live site:
[https://example.com](https://example.com)
- ▸ yt vids
  [Database: Untitled (not exported)]
- ▸ Text
  - ▸ 📚 docs
    [Database: 📚 Docs (not exported)]
"""


def test_slug():
    assert sg.slug("🎨 **5 · Design & UI**") == "design-ui"
    assert sg.slug("🟢 **Phase 0–1 · Foundations** (week 1)") == "phase-0-1-foundations"


def test_every_toggle_gets_its_own_file():
    files = sg.build(GUIDE)
    assert sorted(files) == ["README.md", "changelog.md", "projects/00-connectric-website-redesign.md",
                             "resources/00-text.md", "teaching/00-phase-0-1-foundations.md",
                             "workflow/05-design-ui.md", "workflow/09-code-review.md", "workflow/README.md"]


def test_body_moves_left_and_keeps_every_line():
    files = sg.build(GUIDE)
    assert files["workflow/05-design-ui.md"] == "# 🎨 **5 · Design & UI**\n\n- Use a design system.\n  - nested point\n"
    assert files["projects/00-connectric-website-redesign.md"].endswith("Live site:\n[https://example.com](https://example.com)\n")
    assert "| 2026-12-04 | 48 videos |" in files["changelog.md"]


def test_notion_links_point_to_repo_files():
    files = sg.build(GUIDE)
    assert "(../sources.md)" in files["workflow/09-code-review.md"]
    assert "[📚 Docs: `guide/sources.md`](../sources.md)" in files["resources/00-text.md"]
    assert "not exported" not in "".join(files.values())


def test_readme_indexes_files_and_keeps_the_intro():
    readme = sg.build(GUIDE)["README.md"]
    assert "- [5 · Design & UI](workflow/05-design-ui.md)" in readme
    assert "> How this page works" in readme
    assert "yt vids" not in readme
