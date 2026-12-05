import base64
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("yt_inbox", Path(__file__).resolve().parent.parent / "yt_inbox.py")
yi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(yi)

SAMPLE = """Title: W2 Epi9   Part 1
URL: https://www.youtube.com/watch?v=3T5SZjlj2vI&t=42s

Okay, are you ready to give some feedback? Because as I said before.
"""


def test_parses_the_extension_format():
    assert yi.parse(SAMPLE) == ("W2 Epi9 Part 1", "https://www.youtube.com/watch?v=3T5SZjlj2vI",
                                "Okay, are you ready to give some feedback? Because as I said before.")


def test_ignores_other_clipboard_text():
    assert yi.parse("just some text https://www.youtube.com/watch?v=3T5SZjlj2vI") is None
    assert yi.parse("Title: x\nURL: https://example.com/page\n\ntext") is None
    assert yi.parse("Title: x\nURL: https://youtu.be/3T5SZjlj2vI\n\n") is None   # no transcript


class FakeGitHub:
    def __init__(self, existing=None):
        self.existing, self.calls = existing, []

    def __call__(self, method, path, body=None):
        self.calls.append((method, path, body))
        return self.existing if method == "GET" else {}


def stored(text):
    return {"sha": "abc", "content": base64.b64encode(text.encode()).decode()}


def sent(call):
    return base64.b64decode(call[2]["content"]).decode()


def test_new_video_becomes_a_file_with_status_new():
    gh = FakeGitHub()
    assert yi.file_video(SAMPLE, gh, today="2026-12-05").startswith("✓ Added: W2 Epi9 Part 1")
    (_, get, _), put = gh.calls
    assert get == "/repos/Alicodemaker/yt_research/contents/videos/3T5SZjlj2vI.md?ref=main"
    assert put[0] == "PUT" and put[2]["branch"] == "main" and "sha" not in put[2]
    assert sent(put) == ('---\ntitle: "W2 Epi9 Part 1"\nlink: https://www.youtube.com/watch?v=3T5SZjlj2vI\n'
                         'status: New\nnote: ""\nadded: 2026-12-05\n---\n\n'
                         "Okay, are you ready to give some feedback? Because as I said before.\n")


def test_title_only_video_gets_the_transcript():
    gh = FakeGitHub(stored('---\ntitle: "x"\nstatus: No transcript\n---\n'))
    assert yi.file_video(SAMPLE, gh).startswith("✓ Transcript added")
    put = gh.calls[1]
    assert put[2]["sha"] == "abc" and "status: New" in sent(put)


def test_video_with_a_transcript_already_is_skipped():
    gh = FakeGitHub(stored("---\nstatus: Filed\n---\n\ntext\n"))
    assert yi.file_video(SAMPLE, gh).startswith("- Skipped")
    assert len(gh.calls) == 1


def test_non_transcript_text_makes_no_calls():
    gh = FakeGitHub()
    assert yi.file_video("hello", gh) is None
    assert gh.calls == []
