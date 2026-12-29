import shutil
import subprocess
from pathlib import Path

import pytest

GUARD = Path(__file__).parent.parent / "new-client-site" / "templates" / "launch-guard.mjs"
pytestmark = pytest.mark.skipif(not shutil.which("node"), reason="node is not installed")


def run(*args):
    return subprocess.run(["node", str(GUARD), *map(str, args)], capture_output=True, text=True)


def test_clean_site_passes(tmp_path):
    (tmp_path / "index.html").write_text("<p>Punktering 150 kr.</p><p>sam@cykler.dk</p>")
    assert run(tmp_path).returncode == 0


@pytest.mark.parametrize("text", [
    "[MISSING: pris]",
    "sample: true",
    '{"sample": true}',
    '<img src="/img/sample-bike.abc123.webp" alt="">',
    "mailto:sam@example.com",
    "delivered@resend.dev",
    'data-sitekey="1x00000000000000000000AA"',
    "mailto:kontakt@nordlys.test",
    '"siteUrl": "http://127.0.0.1:8787"',
    '<link rel="canonical" href="http://localhost:4321/">',
    '"database_id": "00000000-0000-0000-0000-000000000000"',
    '"MAIL_FROM": ""',
    '<a href="tel:+4500000000">+45 00 00 00 00</a>',
    "CVR 00000000",
])
def test_blocks_each_marker(tmp_path, text):
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "page.html").write_text("ok\n" + text)
    result = run(tmp_path)
    assert result.returncode == 1
    assert "page.html:2" in result.stdout


def test_blocks_sample_image_file_name(tmp_path):
    (tmp_path / "sample-bike.webp").write_bytes(b"\x00\x01")
    assert run(tmp_path).returncode == 1


def test_missing_folder_fails(tmp_path):
    assert run(tmp_path / "dist").returncode == 1


def test_no_arguments_fails():
    assert run().returncode == 1


def test_real_values_pass(tmp_path):
    (tmp_path / "page.html").write_text(
        'kontakt@nordlys-test.dk +45 20 00 00 00 CVR 10000000 https://nordlys.dk "MAIL_FROM": "hej@nordlys.dk"'
    )
    assert run(tmp_path).returncode == 0
