"""One-time split of docs/guide.md (the Notion snapshot) into one Markdown file per toggle.

    python3 tools/split_guide.py [guide.md] [out folder]

Each top-level toggle ("- ▸ Title" at column 0) becomes guide/<folder>/<NN>-<slug>.md with the
title as its heading and its body moved two spaces left. The changelog section becomes
guide/changelog.md, and guide/README.md gets the page intro and an index of every file.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = {"Guide changelog": None, "Ultimate workflow guide": "workflow",
           "Teaching path": "teaching", "Projects": "projects"}
RESOURCES = {"yt channels", "text", "ai tools"}   # top-level toggles that are reference lists
DROP = {"yt vids"}                                # only held the database views; now videos/
LINKS = [
    (re.compile(r"\[Database: Untitled \(not exported\)\]\n?"), ""),
    (re.compile(r"\[Database: 🎬 YT videos \(not exported\)\]"), "[🎬 YT videos: one file per video in `videos/`](../../videos/)"),
    (re.compile(r"\[Database: 📚 Docs \(not exported\)\]"), "[📚 Docs: `guide/sources.md`](../sources.md)"),
    (re.compile(r"\(https://app\.notion\.com/p/4250409facda81a6a718cc377ff8b1f8\)"), "(../sources.md)"),
]


# ---------- pure logic (tested offline) ----------

def plain_title(title):
    """Readable title: the bold part if there is one, without markdown or emoji."""
    bold = re.search(r"\*\*(.+?)\*\*", title)
    text = bold.group(1) if bold else title
    return re.sub(r"[`*]", "", text).strip()


def slug(title):
    text = re.sub(r"^\d+\s*·\s*", "", plain_title(title)).lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")[:50].rstrip("-") or "untitled"


def section_name(heading):
    """'#### 🧭 Ultimate workflow guide' -> 'Ultimate workflow guide'."""
    text = heading.lstrip("#").strip()
    return next((name for name in FOLDERS if text.endswith(name)), text)


def parse(text):
    """(intro lines, [(section, [lines before first toggle], [(title, body lines)])])."""
    lines = text.split("\n")
    if lines and lines[0].startswith("<!--"):
        lines = lines[1:]
    intro, sections, current = [], [], None
    for line in lines:
        if line.startswith("#### "):
            current = [section_name(line), [], []]
            sections.append(current)
        elif line.startswith("- ▸ "):
            if current is None:
                intro.append(line)              # the Readme toggle stays in the intro
            else:
                current[2].append((line[4:].strip(), []))
        elif current is None:
            intro.append(line)
        elif current[2]:
            current[2][-1][1].append(line)
        else:
            current[1].append(line)
    return intro, [tuple(s) for s in sections]


def dedent(lines):
    return [line[2:] if line.startswith("  ") else line for line in lines]


def fix_links(text):
    for pattern, new in LINKS:
        text = pattern.sub(new, text)
    return text


def tidy(lines):
    return "\n".join(lines).strip("\n") + "\n"


def build(text):
    """{relative path: file text} for the whole guide."""
    intro, sections = parse(text)
    files, index = {}, []
    for name, head, toggles in sections:
        if FOLDERS.get(name, "x") is None:          # the changelog: one file, as it is
            files["changelog.md"] = tidy(["# 📝 Guide changelog", ""] + head)
            index.append(("Guide changelog", [("Guide changelog", "changelog.md")]))
            continue
        entries, numbers = [], {}
        if any(l.strip() for l in head):
            files[f"{FOLDERS[name]}/README.md"] = tidy([f"# {name}", ""] + head)
            entries.append(("About this part", f"{FOLDERS[name]}/README.md"))
        for title, body in toggles:
            key = plain_title(title).lower()
            if key in DROP:
                continue
            folder = "resources" if key in RESOURCES else FOLDERS.get(name, "other")
            n = numbers.get(folder, 0)
            numbers[folder] = n + 1
            own = re.match(r"(\d+)\s*·", plain_title(title))
            n = int(own.group(1)) if own else n
            path = f"{folder}/{n:02d}-{slug(title)}.md"
            files[path] = tidy([f"# {title}", ""] + dedent(body))
            entries.append((plain_title(title), path))
        index.append((name, entries))
    readme = ["# Build with AI", "",
              "The guide, one file per topic. Videos are in [`videos/`](../videos/), "
              "official sources in [sources.md](sources.md).", ""]
    for name, entries in index:
        readme += [f"## {name}", ""] + [f"- [{t}]({p})" for t, p in entries] + [""]
    body = dedent([l for l in intro if not l.startswith(("# Build with AI", "- ▸ "))])
    readme += ["## How this guide works", ""] + body
    files["README.md"] = tidy(readme)
    return {path: fix_links(text) for path, text in files.items()}


def main(argv):
    src = Path(argv[0]) if argv else ROOT / "docs" / "guide.md"
    out = Path(argv[1]) if len(argv) > 1 else ROOT / "guide"
    for path, text in build(src.read_text(encoding="utf-8")).items():
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print(f"{path}: {len(text):,} characters")


if __name__ == "__main__":
    main(sys.argv[1:])
