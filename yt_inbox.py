"""Save YouTube transcripts into this repo's videos/ folder, straight from the clipboard.

Start it, copy videos with the "Copy YouTube Transcript" Chrome extension (it copies
"Title: ...", "URL: ...", a blank line, then the transcript), and each one is saved as
videos/<video id>.md with status: New, through the GitHub API (no git needed).
Press Q (or close the window) to stop.

    Double-click yt_inbox.py on the Desktop, or run:
    python "%USERPROFILE%\\Desktop\\yt_inbox.py"

Needs the YT_GITHUB_TOKEN environment variable: a GitHub fine-grained token for the
yt_research repo only, with Contents: Read and write. Windows only. Standard library only.
"""
import base64
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = "Alicodemaker/yt_research"
BRANCH = "main"
GITHUB = "https://api.github.com"
TAKE_FOCUS = False  # True: the window also takes the keyboard (then click back into Chrome to copy the next one)


class GitHubError(Exception):
    pass


# ---------- pure logic (tested offline) ----------

def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/|embed/)([\w-]{11})", url)
    return m.group(1) if m else None


def parse(text):
    """(title, canonical url, transcript) from the extension's text, or None if it isn't one."""
    title = re.search(r"^\s*Title:[ \t]*(.+?)\s*$", text, re.M)
    url = re.search(r"^\s*URL:[ \t]*(\S+)", text, re.M)
    vid = video_id(url.group(1)) if url else None
    if not (title and vid):
        return None
    transcript = text[url.end():].strip()
    if not transcript:
        return None
    return re.sub(r"\s+", " ", title.group(1)), f"https://www.youtube.com/watch?v={vid}", transcript


def video_file(title, url, transcript, added):
    """The text of videos/<id>.md."""
    return (f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\nlink: {url}\nstatus: New\n"
            f'note: ""\nadded: {added}\n---\n\n{transcript}\n')


def status_of(text):
    m = re.search(r"^status:[ \t]*(.*?)\s*$", text, re.M)
    return m.group(1) if m else ""


def file_video(text, api, today=None):
    """Save one copied video. Returns a message line, or None if the text isn't a transcript."""
    parsed = parse(text)
    if not parsed:
        return None
    title, url, transcript = parsed
    words = f"{len(transcript.split()):,} words"
    path = f"/repos/{REPO}/contents/videos/{video_id(url)}.md"
    existing = api("GET", f"{path}?ref={BRANCH}")
    body = {"branch": BRANCH,
            "content": base64.b64encode(video_file(title, url, transcript,
                                                   today or datetime.date.today().isoformat()).encode()).decode()}
    if existing:
        old = base64.b64decode(existing["content"]).decode("utf-8")
        if status_of(old) != "No transcript":
            return f"- Skipped, already in the repo: {title}"
        api("PUT", path, {**body, "sha": existing["sha"], "message": f"Transcript added: {title}"})
        return f"✓ Transcript added: {title} ({words})"
    api("PUT", path, {**body, "message": f"Video added: {title}"})
    return f"✓ Added: {title} ({words})"


# ---------- GitHub API and Windows clipboard (run on the PC) ----------

def api(method, path, body=None):
    """One GitHub call. A GET of a missing file returns None."""
    request = urllib.request.Request(
        GITHUB + path, method=method, data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {os.environ['YT_GITHUB_TOKEN']}",
                 "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
                 "User-Agent": "yt-inbox"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as e:
            if e.code == 404 and method == "GET":
                return None
            if e.code == 401:
                raise GitHubError("GitHub rejected YT_GITHUB_TOKEN. Make a new token and run setx again.")
            if e.code in (403, 404):
                raise GitHubError(f"No access to {REPO}. The token needs this repo with Contents: Read and write.")
            if e.code in (409, 422, 502, 503) and attempt < 2:   # someone else committed at the same moment
                time.sleep(1 + attempt)
                continue
            raise GitHubError(f"GitHub error {e.code}: {e.read().decode(errors='replace')[:300]}")


def clipboard():
    """Functions to read the clipboard text and its change counter (Windows only)."""
    import ctypes
    from ctypes import wintypes
    user32, kernel32 = ctypes.WinDLL("user32"), ctypes.WinDLL("kernel32")
    user32.OpenClipboard.argtypes = [wintypes.HWND]
    user32.GetClipboardData.argtypes = [wintypes.UINT]
    user32.GetClipboardData.restype = wintypes.HANDLE
    user32.GetClipboardSequenceNumber.restype = wintypes.DWORD
    kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalLock.restype = wintypes.LPVOID
    kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]

    def read():
        for _ in range(5):   # another app may hold the clipboard for a moment
            if user32.OpenClipboard(None):
                break
            time.sleep(0.1)
        else:
            return None
        try:
            handle = user32.GetClipboardData(13)   # CF_UNICODETEXT
            pointer = kernel32.GlobalLock(handle) if handle else None
            if not pointer:
                return None
            try:
                return ctypes.wstring_at(pointer)
            finally:
                kernel32.GlobalUnlock(handle)
        finally:
            user32.CloseClipboard()

    return read, user32.GetClipboardSequenceNumber


def window_raiser():
    """A function that brings this script's window to the front (Windows only).

    The window is the one in the foreground when the script starts: the one you typed the
    command into. That works for both the classic console and Windows Terminal.
    """
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.WinDLL("user32")
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND] + [ctypes.c_int] * 4 + [wintypes.UINT]
    user32.IsIconic.argtypes = user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    window = user32.GetForegroundWindow()
    topmost, not_topmost = (wintypes.HWND(ctypes.c_size_t(n).value) for n in (-1, -2))
    flags = 0x0001 | 0x0002 | 0x0010   # keep size, keep position, don't take the keyboard

    def raise_window():
        if not window:
            return
        if user32.IsIconic(window):
            user32.ShowWindow(window, 4)   # un-minimise without taking the keyboard
        user32.SetWindowPos(window, topmost, 0, 0, 0, 0, flags)       # jump above everything...
        user32.SetWindowPos(window, not_topmost, 0, 0, 0, 0, flags)   # ...without staying stuck on top
        if TAKE_FOCUS:
            user32.keybd_event(0x12, 0, 0, 0)   # tap Alt: Windows only lets a window take focus after a key press
            user32.keybd_event(0x12, 0, 2, 0)
            user32.SetForegroundWindow(window)

    return raise_window


def main():
    try:
        import msvcrt
    except ImportError:
        sys.exit("This script runs on Windows only.")
    if not os.environ.get("YT_GITHUB_TOKEN"):
        sys.exit("YT_GITHUB_TOKEN is not set. Run: setx YT_GITHUB_TOKEN \"your-token\" and open a new Command Prompt.")
    read, sequence = clipboard()
    raise_window = window_raiser()
    last = sequence()   # ignore whatever was copied before starting
    filed = 0
    print("Watching the clipboard. Copy videos with the extension. Press Q to stop.\n", flush=True)
    while True:
        if msvcrt.kbhit() and msvcrt.getwch().lower() == "q":
            break
        if sequence() != last:
            last = sequence()
            text = read()
            try:
                message = file_video(text, api) if text else None
            except GitHubError as e:
                print(f"✗ {e}", flush=True)
                raise_window()
                if "YT_GITHUB_TOKEN" in str(e) or "No access" in str(e):
                    break
                continue
            except OSError as e:   # network trouble: keep watching
                print(f"✗ Could not reach GitHub ({e}). Copy that video again in a moment.", flush=True)
                raise_window()
                continue
            if message:
                print(message, flush=True)
                raise_window()
                filed += message.startswith("✓")
        time.sleep(0.3)
    print(f"\nSaved {filed} video{'s' if filed != 1 else ''}. Bye.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:   # setup problems: show the message instead of closing at once
        if e.code not in (None, 0):
            print(e.code)
    except KeyboardInterrupt:
        print("\nStopped.")
    except Exception as e:   # anything unexpected: show it, so a double-clicked window doesn't just vanish
        print(f"\nUnexpected error: {e!r}")
    input("\nPress Enter to close this window.")
