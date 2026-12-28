#!/usr/bin/env python3
"""Check the WCAG contrast of an LWPR stylesheet. Standard library only.

Usage: python3 check_contrast.py styles.css [--pair TEXT BACKGROUND]...

Reads the :root variables and the color, background, button, badge and form
classes from a CSS file (or an HTML file with a <style> block). Prints every
pair with its ratio. Exits 1 if a pair fails, 2 if the file can't be checked.
"""
import argparse
import re
import sys

STATES = ("", ":hover", ":active")


class CheckError(Exception):
    pass


def parse_rules(text):
    """Return {selector: {property: value}}. Rules inside @media are included."""
    styles = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)
    css = re.sub(r"/\*.*?\*/", "", "\n".join(styles) or text, flags=re.S)
    reject_nesting(css)
    # ".btn-solid:hover:not(:disabled)" counts as ".btn-solid:hover".
    css = re.sub(r":not\((?:[^()]|\([^()]*\))*\)", "", css)
    rules = {}
    for selectors, body in re.findall(r"([^{};]+)\{([^{}]*)\}", css):
        declarations = {}
        for part in body.split(";"):
            if ":" in part:
                name, value = part.split(":", 1)
                declarations[name.strip().lower()] = value.replace("!important", "").strip()
        for selector in selectors.split(","):
            # "a.btn-solid" counts as ".btn-solid".
            name = re.sub(r"^[a-z][a-z0-9]*(?=\.)", "", " ".join(selector.split()))
            rules.setdefault(name, {}).update(declarations)
    return rules


def reject_nesting(css):
    """Nested rules would be skipped without a word, so refuse them."""
    open_blocks = []
    for prelude, bracket in re.findall(r"([^{};]*)([{};])", css):
        if bracket == "{":
            if any(not outer.startswith("@") for outer in open_blocks):
                raise CheckError(f"nested CSS near '{prelude.strip()}' (check the compiled, "
                                 "un-nested CSS instead)")
            open_blocks.append(prelude.strip())
        elif bracket == "}" and open_blocks:
            open_blocks.pop()


def parse_color(value, variables, depth=0):
    """Return (r, g, b, alpha) for a hex color, rgb(), a variable or a keyword."""
    value = value.strip()
    if depth > 10:
        raise CheckError(f"variable loop at {value}")
    reference = re.fullmatch(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.+))?\)", value)
    if reference:
        name, fallback = reference.groups()
        if name in variables:
            return parse_color(variables[name], variables, depth + 1)
        if fallback:
            return parse_color(fallback, variables, depth + 1)
        raise CheckError(f"variable {name} is not defined")
    if re.fullmatch(r"#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", value):
        digits = value[1:]
        if len(digits) <= 4:
            digits = "".join(c * 2 for c in digits)
        channels = [int(digits[i:i + 2], 16) for i in range(0, len(digits), 2)]
        return (*channels[:3], channels[3] / 255 if len(channels) == 4 else 1.0)
    rgb = re.fullmatch(r"rgba?\(([^)]+)\)", value)
    if rgb:
        parts = re.split(r"[\s,/]+", rgb.group(1).strip())
        if len(parts) in (3, 4) and not any(p.endswith("%") for p in parts[:3]):
            alpha = parts[3] if len(parts) == 4 else "1"
            alpha = float(alpha[:-1]) / 100 if alpha.endswith("%") else float(alpha)
            return (*(float(p) for p in parts[:3]), alpha)
    keywords = {"transparent": (0, 0, 0, 0.0), "none": (0, 0, 0, 0.0),
                "white": (255, 255, 255, 1.0), "black": (0, 0, 0, 1.0)}
    if value.lower() in keywords:
        return keywords[value.lower()]
    if f"--{value}" in variables:
        return parse_color(variables[f"--{value}"], variables, depth + 1)
    raise CheckError(f"can't read the color '{value}' (use hex or rgb)")


def over(top, bottom):
    """Lay a see-through color on an opaque one."""
    alpha = top[3]
    return (*(t * alpha + b * (1 - alpha) for t, b in zip(top[:3], bottom[:3])), 1.0)


def luminance(color):
    channels = []
    for value in color[:3]:
        c = value / 255
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def ratio(text, background):
    """Contrast ratio of a color on an opaque background."""
    a, b = luminance(over(text, background)), luminance(background)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def background_of(rule):
    return rule.get("background-color") or rule.get("background")


def border_of(rule):
    if "border-color" in rule:
        return rule["border-color"]
    match = re.search(r"(var\([^)]*\)|#\w+|rgba?\([^)]*\))\s*$", rule.get("border", ""))
    return match.group(1) if match else None


def collect_pairs(rules, variables):
    """Return [(label, text, background, needed ratio)] with opaque backgrounds."""
    def color(value):
        return parse_color(value, variables)

    page = color(background_of(rules.get("body", {})) or "var(--primary-light-1)")
    if page[3] < 1:
        page = over(page, (255, 255, 255, 1.0))
    surfaces = {"light": {"page": page}, "dark": {}, "brand": {}}
    for selector, rule in rules.items():
        match = re.fullmatch(r"\.(bg-(light|dark|brand)-\d+|card)", selector)
        if match and background_of(rule):
            surfaces[match.group(2) or "light"][match.group(1)] = over(
                color(background_of(rule)), page)
    if not surfaces["dark"] and "--primary-dark-1" in variables:
        surfaces["dark"]["primary-dark-1"] = over(color("var(--primary-dark-1)"), page)

    pairs = []

    def add(label, text, background, places, needed=4.5):
        layer = color(background) if background else (0, 0, 0, 0.0)
        if layer[3] == 1:
            pairs.append((label, color(text), layer, needed))
        else:
            for name, surface in places.items():
                pairs.append((f"{label} on {name}", color(text), over(layer, surface), needed))

    if "color" in rules.get("body", {}):
        add("body text", rules["body"]["color"], None, {"page": page})

    for selector, rule in rules.items():
        role = re.fullmatch(r"\.[\w-]+-on-(light|dark)(:[\w-]+)?", selector)
        if role and not selector.startswith(".btn-") and "color" in rule:
            add(selector, rule["color"], None, surfaces[role.group(1)])
        brand = re.fullmatch(r"\.text-on-(brand-\d+)", selector)
        if brand and "color" in rule:
            place = f"bg-{brand.group(1)}"
            add(selector, rule["color"], f"var(--primary-{brand.group(1)})", {place: page})
        if re.fullmatch(r"\.badge-\d+", selector) and "color" in rule:
            # Near-white text means the badge is meant for dark sections.
            light_text = luminance(color(rule["color"])) > 0.6
            add(selector, rule["color"], background_of(rule),
                surfaces["dark" if light_text else "light"])
        if re.fullmatch(r"\.field-(label|help|error|success)", selector) and "color" in rule:
            add(selector, rule["color"], None, surfaces["light"])

    buttons = [s for s in rules if re.fullmatch(r"\.btn-[\w-]+", s) and "color" in rules[s]]
    for button in buttons:
        places = surfaces["dark" if button.endswith("-on-dark") else "light"]
        look = {}
        for state in STATES:
            changes = rules.get(button + state, {})
            if state and not changes:
                continue
            # A pressed button is normally hovered too, so states build on each other.
            look = {"color": changes.get("color", look.get("color")),
                    "background": background_of(changes) or look.get("background")}
            add(button + state, look["color"], look["background"], places)

    field = rules.get(".field-input", {})
    if field:
        fill = background_of(field)
        if "color" in field:
            add(".field-input text", field["color"], fill, surfaces["light"])
        placeholder = rules.get(".field-input::placeholder", {})
        if "color" in placeholder:
            add(".field-input placeholder", placeholder["color"], fill, surfaces["light"])
        for state in ("", ":hover", '[aria-invalid="true"]'):
            border = border_of(rules.get(".field-input" + state, {}))
            if border:
                add(f".field-input{state} border", border, None, surfaces["light"], 3)

    # The focus outline sits outside the element, on the section's background.
    default_ring = variables.get("--focus-ring")
    if default_ring:
        for places in surfaces.values():
            for name, surface in places.items():
                if name == "primary-dark-1":
                    continue  # stand-in surface, no real section to focus in
                ring = rules.get(f".{name}", {}).get("--focus-ring", default_ring)
                pairs.append((f"focus ring on {name}", color(ring), surface, 3))
    return pairs


def unchecked(rules):
    """Return selectors that set a text or background color but aren't read above."""
    known = re.compile(
        r"(:root|body|\.bg-(light|dark|brand)-\d+|\.card|\.[\w-]+-on-(light|dark)(:[\w-]+)?"
        r"|\.text-on-brand-\d+|\.badge-\d+|\.btn-[\w-]+(:hover|:active)?"
        r"|\.field-(label|help|error|success)"
        r"|\.field-input(:hover|::placeholder|\[aria-invalid=\"true\"\])?)")
    return [s for s, rule in rules.items()
            if ("color" in rule or background_of(rule)) and not known.fullmatch(s)
            and "disabled" not in s]


def main():
    parser = argparse.ArgumentParser(description="Check the contrast of an LWPR stylesheet.")
    parser.add_argument("file", help="CSS file, or HTML file with a <style> block")
    parser.add_argument("--pair", nargs=2, action="append", default=[],
                        metavar=("TEXT", "BACKGROUND"),
                        help="extra pair, as hex colors or variable names")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8") as handle:
            rules = parse_rules(handle.read())
        variables = {k: v for k, v in rules.get(":root", {}).items() if k.startswith("--")}
        if not variables:
            raise CheckError("no :root variables found")
        pairs = collect_pairs(rules, variables)
        page = parse_color("var(--primary-light-1)", variables)
        for text, background in args.pair:
            pairs.append((f"{text} on {background}", parse_color(text, variables),
                          over(parse_color(background, variables), page), 4.5))
    except (OSError, ValueError, CheckError) as error:
        print(f"Can't check: {error}", file=sys.stderr)
        return 2

    failed = 0
    for label, text, background, needed in pairs:
        value = ratio(text, background)
        passed = value >= needed
        failed += not passed
        # Cut a failing ratio instead of rounding, so 4.499 never shows as 4.50.
        shown = value if passed else int(value * 100) / 100
        print(f"{'pass' if passed else 'FAIL'}  {shown:5.2f}:1  "
              f"(needs {needed}:1)  {label}")
    print(f"\n{len(pairs)} pairs checked, {failed} failed.")
    if not any(label.startswith(".btn-") for label, *_ in pairs):
        print("Note: no btn-* class with a text color was found, so no buttons were checked.")
    others = unchecked(rules)
    if others:
        print("NOT CHECKED, add their text and background with --pair: " + ", ".join(others))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
