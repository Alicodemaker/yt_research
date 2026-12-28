import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = (Path(__file__).parent.parent
          / "docs/rino/fixed-skills/lwpr-css-framework/scripts/check_contrast.py")

CSS = """
:root {
  --primary-brand-1: #E06E1C; --primary-brand-2: #A0480C;
  --primary-light-1: #FDFCFB; --primary-light-2: #F8F1EB; --primary-light-3: #EBDCD0;
  --primary-dark-1: DARK1; --primary-dark-2: #3D3029; --primary-dark-3: #66554A;
  --primary-on-brand-1: var(ON1); --primary-on-brand-2: var(--primary-light-1);
  --primary-transparent-1: #E06E1C1F; --focus-ring: var(--primary-dark-1);
}
body { color: var(--primary-dark-2); background: var(--primary-light-1); }
.bg-light-2 { background-color: var(--primary-light-2); }
.bg-dark-1 { background-color: var(--primary-dark-1); --focus-ring: var(--primary-light-1); }
.subtitle-on-dark { color: var(--primary-brand-1); }
.badge-1 { background: var(--primary-transparent-1); color: var(--primary-brand-2); }
.btn-solid { color: var(--primary-on-brand-1); background: var(--primary-brand-1); }
.btn-solid:hover { color: var(--primary-on-brand-2); background: var(--primary-brand-2); }
.field-input { color: var(--primary-dark-2); background: var(--primary-light-1);
  border-width: 1px; border-style: solid; border-color: var(--primary-dark-3); }
"""


def check(tmp_path, *args, dark="#1C120C", on="--primary-dark-1", css=CSS):
    path = tmp_path / "styles.css"
    path.write_text(css.replace("DARK1", dark).replace("ON1", on))
    return subprocess.run([sys.executable, str(SCRIPT), str(path), *args],
                          capture_output=True, text=True)


def test_known_ratios_on_the_real_orange(tmp_path):
    result = check(tmp_path, "--pair", "#FFFFFF", "#E06E1C", "--pair", "#000", "#E06E1C",
                   "--pair", "#2D2926", "primary-brand-1")
    lines = {line.split("  ")[-1]: line for line in result.stdout.splitlines()}
    assert "FAIL   3.27:1" in lines["#FFFFFF on #E06E1C"]
    assert "pass   6.42:1" in lines["#000 on #E06E1C"]
    assert "FAIL   4.40:1" in lines["#2D2926 on primary-brand-1"]


def test_good_palette_passes(tmp_path):
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout


def test_white_button_text_fails(tmp_path):
    result = check(tmp_path, on="--primary-light-1")
    assert result.returncode == 1
    assert [l.split()[-1] for l in result.stdout.splitlines() if l.startswith("FAIL")] == [".btn-solid"]


def test_soft_near_black_button_text_fails(tmp_path):
    result = check(tmp_path, dark="#2D2926")
    assert result.returncode == 1
    assert "FAIL   4.40:1  (needs 4.5:1)  .btn-solid\n" in result.stdout


def test_hover_that_only_changes_the_background_is_checked(tmp_path):
    css = CSS.replace(".btn-solid:hover { color: var(--primary-on-brand-2);", ".btn-solid:hover {")
    result = check(tmp_path, css=css)
    assert result.returncode == 1
    assert ".btn-solid:hover" in result.stdout.split("FAIL", 1)[1].splitlines()[0]


@pytest.mark.parametrize("css", ["p { color: red; }", ":root { --primary-light-1: hotpink; }",
                                 CSS.replace("--primary-dark-3: #66554A;", "")])
def test_unreadable_css_is_an_error_not_a_pass(tmp_path, css):
    result = check(tmp_path, css=css)
    assert result.returncode == 2
    assert "Can't check" in result.stderr and "Traceback" not in result.stderr


WHITE_HOVER = "color: #FFF; background: var(--primary-brand-1); }"


@pytest.mark.parametrize("selector", [
    ".btn-solid:hover:not(:disabled)",
    '.btn-solid:hover:not([aria-disabled="true"], :disabled)',
    "a.btn-solid:hover, button.btn-solid:hover",
])
def test_other_ways_to_write_a_button_rule_are_checked(tmp_path, selector):
    result = check(tmp_path, css=f"{CSS}\n{selector} {{ {WHITE_HOVER}")
    assert result.returncode == 1
    assert ".btn-solid:hover" in result.stdout.split("FAIL", 1)[1].splitlines()[0]


def test_rules_inside_media_are_checked(tmp_path):
    css = f"{CSS}\n@media (hover: hover) {{ .btn-solid:hover {{ {WHITE_HOVER} }}"
    assert check(tmp_path, css=css).returncode == 1


def test_nested_css_is_refused(tmp_path):
    result = check(tmp_path, css=f"{CSS}\n.btn-x {{ color: #000; &:hover {{ {WHITE_HOVER} }}")
    assert result.returncode == 2
    assert "nested CSS" in result.stderr


def test_on_dark_classes_are_checked_without_a_dark_background_class(tmp_path):
    css = "\n".join(l for l in CSS.splitlines() if not l.startswith(".bg-dark-1"))
    css += "\n.btn-outline-on-dark { color: var(--primary-dark-3); background: transparent; }"
    result = check(tmp_path, css=css)
    assert result.returncode == 1
    assert ".btn-outline-on-dark on primary-dark-1" in result.stdout


def test_badge_with_light_text_is_checked_on_dark(tmp_path):
    result = check(tmp_path, css=CSS + "\n.badge-2 { background: #FFFFFF1F; color: #FDFCFB; }")
    assert result.returncode == 0, result.stdout
    assert ".badge-2 on bg-dark-1" in result.stdout


def test_project_classes_are_listed_as_not_checked(tmp_path):
    result = check(tmp_path, css=CSS + "\n.cta { color: #FFF; background: #E06E1C; }")
    assert "NOT CHECKED" in result.stdout and ".cta" in result.stdout


def test_odd_color_is_an_error_without_a_traceback(tmp_path):
    result = check(tmp_path, css=CSS + "\n.badge-3 { color: rgb(none 0 0); }")
    assert result.returncode == 2 and "Traceback" not in result.stderr


def test_page_without_dark_sections_passes(tmp_path):
    css = "\n".join(l for l in CSS.splitlines() if not l.startswith(".bg-dark-1"))
    result = check(tmp_path, css=css)
    assert result.returncode == 0, result.stdout


def test_brand_colored_badge_text_is_checked_on_light(tmp_path):
    css = CSS.replace("color: var(--primary-brand-2); }\n.btn-solid {",
                      "color: var(--primary-brand-1); }\n.btn-solid {")
    assert css != CSS
    result = check(tmp_path, css=css)
    assert result.returncode == 1
    assert ".badge-1 on page" in result.stdout.split("FAIL", 1)[1].splitlines()[0]
