import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "update_yt_batch", Path(__file__).resolve().parent.parent / "tools" / "update_yt_batch.py")
ub = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ub)


def video(status, title, added):
    return (f'---\ntitle: {title}\nlink: https://www.youtube.com/watch?v=x\nstatus: {status}\n'
            f'note: ""\nadded: {added}\n---\n')


def test_only_no_transcript_videos_oldest_first(tmp_path):
    (tmp_path / "BBBBBBBBBBB.md").write_text(video("No transcript", '"Second $29k"', "2026-12-02"), encoding="utf-8")
    (tmp_path / "-bv2xKQzZio.md").write_text(video("No transcript", '"First \\u2019s"', "2026-12-01"), encoding="utf-8")
    (tmp_path / "AAAAAAAAAAA.md").write_text(video("New", '"Has transcript"', "2026-11-01"), encoding="utf-8")
    assert ub.no_transcript_videos(tmp_path) == [("-bv2xKQzZio", "First ’s"), ("BBBBBBBBBBB", "Second $29k")]


def test_replaces_only_the_video_list():
    script = "A = 1\nVIDEOS = [\n    ('old', 'Old'),\n]\n\nB = 2\n"
    assert ub.with_videos(script, [("x", "It's")]) == "A = 1\nVIDEOS = [\n    ('x', \"It's\"),\n]\n\nB = 2\n"
