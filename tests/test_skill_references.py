"""The prompts in new-client-site/references/ must stay word for word equal to guide toggle 17."""
import re
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "guide" / "workflow" / "17-templates-checklists.md"
REFERENCES = ROOT / "new-client-site" / "references"


def guide_blocks(title):
    """The fenced blocks under one '- ▸' item of toggle 17, without the list indent."""
    text = GUIDE.read_text(encoding="utf-8")
    items = [item for item in re.split(r"^- ▸ ", text, flags=re.M) if item.startswith(title)]
    assert len(items) == 1, f"toggle 17 has {len(items)} items starting with {title!r}"
    fences = re.findall(r"^  ```.*?^  ```$", items[0], flags=re.M | re.S)
    return "\n\n".join(textwrap.dedent(fence) for fence in fences) + "\n"


@pytest.mark.parametrize("name, title", [
    ("first-prototype.md", "📄 First prototype"),
    ("prototype-to-astro.md", "📄 HTML prototype to Astro"),
    ("launch-check.md", "📄 Site-launch check"),
    ("handover.md", "📄 HANDOVER.md template"),
])
def test_copy_matches_guide(name, title):
    assert (REFERENCES / name).read_text(encoding="utf-8") == guide_blocks(title)
