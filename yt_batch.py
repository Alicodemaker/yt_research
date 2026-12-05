"""Fetch many YouTube transcripts on your PC, one after another (fallback for big batches).

Run yt_inbox.py in another window first: each transcript is copied in the same format as the
"Copy YouTube Transcript" extension, so yt_inbox.py saves it to videos/<id>.md in the repo.
A .txt copy also goes to Desktop/yt_transcripts. The list below is refreshed by
tools/update_yt_batch.py (videos with status: No transcript).

    python "%USERPROFILE%\\Desktop\\yt_batch.py"
"""
import os, random, re, subprocess, sys, time

try:
    import msvcrt   # Windows keyboard access, for the P = pause key
except ImportError:
    msvcrt = None
from pathlib import Path
from youtube_transcript_api import YouTubeTranscriptApi

# Videos to fetch: (video ID, title). Add or remove lines as you like.
VIDEOS = [
]

LANGS = ['en', 'da']   # caption languages, in order of preference
WAIT = (20, 30)        # seconds between videos, random in this range: looks less like a bot
BREAK_EVERY = 20       # after this many videos fetched...
BREAK = 60             # ...take a break of this many seconds


def desktop():
    """The real Desktop folder, also when OneDrive has moved it."""
    try:
        import winreg
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                             r'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders')
        return Path(os.path.expandvars(winreg.QueryValueEx(key, 'Desktop')[0]))
    except (ImportError, OSError):
        return Path.home() / 'Desktop'


def p_pressed():
    """True if P was pressed since the last check (other keys are ignored)."""
    pressed = False
    while msvcrt and msvcrt.kbhit():
        if msvcrt.getwch().lower() == 'p':
            pressed = True
    return pressed


def wait(seconds):
    """Wait between videos. P pauses, P again continues."""
    end = time.time() + seconds
    while time.time() < end:
        if p_pressed():
            print('  Paused. Press P to continue.', flush=True)
            while not p_pressed():
                time.sleep(0.1)
            print('  Continuing.', flush=True)
            end = time.time() + seconds   # full wait again, so you can finish pasting
        time.sleep(0.1)


def copy_to_clipboard(text):
    # UTF-16 keeps characters like ’ and é intact
    subprocess.run('clip', input=text.encode('utf-16'), check=True)


OUT = desktop() / 'yt_transcripts'
OUT.mkdir(parents=True, exist_ok=True)
print('Tip: press P to pause, and P again to continue.\n')
api = YouTubeTranscriptApi()
done = skipped = failed = 0
fetched = 0   # videos actually requested from YouTube (skipped ones don't count)

for n, (vid, title) in enumerate(VIDEOS, 1):
    name = re.sub(r'[<>:"/\\|?*]', '', title).strip()[:80]
    path = OUT / f'{n:02d} {name}.txt'
    if any(f.name[3:] == f'{name}.txt' for f in OUT.glob('*.txt')):   # fetched in this or an earlier batch
        skipped += 1
        continue
    print(f'[{n}/{len(VIDEOS)}] {title} ... ', end='', flush=True)
    fetched += 1
    try:
        text = ' '.join(p.text for p in api.fetch(vid, languages=LANGS))
        path.write_text(text, encoding='utf-8')
        copy_to_clipboard(f'Title: {title}\nURL: https://www.youtube.com/watch?v={vid}\n\n{text}')
        print(f'saved + copied ({len(text.split())} words): yt_inbox.py files it in the repo')
        done += 1
    except Exception as e:
        kind = type(e).__name__
        print(f'FAILED: {kind}')
        if 'Block' in kind or '429' in str(e):
            print('\nYouTube is blocking you. Stop for today (or restart your router), then run again;'
                  ' finished videos are skipped.')
            break
        failed += 1   # e.g. no captions: move on to the next video
    if fetched % BREAK_EVERY == 0:
        print(f'  {BREAK_EVERY} videos done: taking a {BREAK} second break.', flush=True)
        wait(BREAK)
    else:
        wait(random.uniform(*WAIT))

print(f'\nDone: {done} saved, {skipped} already there, {failed} without captions. Files are in {OUT}')
