"""Refresh the video list in yt_batch.py from the videos/ folder.

Usage: python3 tools/update_yt_batch.py

Uses every videos/<id>.md with status: No transcript (oldest `added` first).
Prints one line: the number of videos now in yt_batch.py.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCH = ROOT / "yt_batch.py"


def field(text, name):
    m = re.search(rf"^{name}:[ \t]*(.*?)\s*$", text, re.M)
    if not m:
        return ""
    value = m.group(1)
    if value.startswith('"'):
        try:
            return json.loads(value)
        except ValueError:
            pass
    return value.strip("'\"")


def no_transcript_videos(folder):
    """(video ID, title) for each video file with status: No transcript, oldest first."""
    rows = []
    for path in sorted(Path(folder).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if field(text, "status") == "No transcript":
            rows.append((field(text, "added"), path.stem, field(text, "title") or path.stem))
    return [(vid, title) for _, vid, title in sorted(rows)]


def with_videos(script, videos):
    body = "".join(f"    ({vid!r}, {title!r}),\n" for vid, title in videos)
    return re.sub(r"(?ms)^VIDEOS = \[\n.*?^\]\n", lambda _: f"VIDEOS = [\n{body}]\n", script, count=1)


if __name__ == "__main__":
    videos = no_transcript_videos(ROOT / "videos")
    BATCH.write_text(with_videos(BATCH.read_text(encoding="utf-8"), videos), encoding="utf-8")
    print(f"{len(videos)} videos in yt_batch.py")
