"""Draw the synthetic pacing preview from the exact local CSV and CLI output."""
import json
from pathlib import Path
from subprocess import check_output
from sys import executable

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[2]
CSV = "tests/google-ads-budget-pacing/input/daily-spend.csv"
CLI = "skills/google-ads-budget-pacing/scripts/pacing.py"
OPTIONS = "--as-of 2026-02-07 --target 2800 --currency USD --campaign-id 101 --campaign-id 202"
OUTPUT = ROOT / "assets/features/budget-pacing.gif"

BG = "#111a27"
CARD = "#1c2a3a"
TYPE = "#edf2f7"
SOFT = "#a9bbcc"
ACCENT = "#7de2c2"


def frame(stage, report):
    image = Image.new("RGB", (1040, 490), BG)
    draw = ImageDraw.Draw(image)

    def label(x, y, value, size, color=TYPE):
        draw.text((x, y), value, font=ImageFont.load_default(size=size), fill=color)

    def pointer(x, y):
        draw.polygon(
            [(x, y), (x, y + 23), (x + 6, y + 18), (x + 10, y + 27),
             (x + 15, y + 25), (x + 10, y + 16), (x + 20, y + 15)],
            fill=TYPE, outline=BG,
        )

    label(44, 32, "Google Ads budget pacing", 33)
    label(860, 42, "SYNTHETIC", 21, ACCENT)
    draw.rounded_rectangle((44, 94, 996, 190), radius=13, fill=CARD)
    label(65, 110, "CSV export", 20, SOFT)
    if stage >= 1:
        draw.rounded_rectangle((64, 139, 280, 177), radius=8, outline=ACCENT, width=2)
    label(75, 145, "daily-spend.csv", 23)
    label(319, 147, "Feb 1 to 7, 2026  ·  2 campaigns  ·  USD", 20, SOFT)
    if stage <= 1:
        pointer(330 - stage * 100, 163)

    draw.rounded_rectangle((44, 208, 996, 431), radius=13, fill=CARD)
    label(65, 224, "TERMINAL", 18, SOFT)
    if stage < 2:
        label(65, 266, "$", 24, ACCENT)
    else:
        label(65, 261, "$ python -B " + CLI, 20, ACCENT)
        label(88, 290, CSV, 20)
        label(88, 319, OPTIONS, 19, SOFT)
    if stage == 2:
        pointer(858, 326)
    if stage == 3:
        label(65, 364, "Reading closed days...", 24, SOFT)
    if stage == 4:
        draw.rounded_rectangle((64, 356, 976, 413), radius=9, fill="#223f40")
        label(84, 367, f"${float(report['spend']):,.0f} spent", 30, ACCENT)
        label(442, 367, f"${float(report['required_daily_spend']):,.2f} per remaining day", 30, ACCENT)

    if stage == 4:
        label(47, 448, f"{report['days_elapsed']} of {report['days_in_month']} days closed  ·  "
              f"${float(report['target_remaining']):,.0f} remaining across {report['days_remaining']} days", 21, SOFT)
    return image


def main():
    report = json.loads(check_output([executable, "-B", CLI, CSV, *OPTIONS.split()], cwd=ROOT))
    frames = [frame(stage, report) for stage in range(5)]
    frames[0].save(
        OUTPUT, save_all=True, append_images=frames[1:],
        duration=[850, 600, 1450, 400, 3100], loop=0, optimize=True,
    )


if __name__ == "__main__":
    main()
