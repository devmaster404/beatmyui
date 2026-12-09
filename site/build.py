"""Builds each direction's index.html / design-system.html from *.src.html by inlining pixel icons.
Icons are ASCII pixel maps: '#' = ink, 'o' = accent. Run: python build.py"""
import pathlib, re

ICONS = {
 "pump": [
  "....########....",
  ".......##.......",
  ".......##.......",
  "......####......",
  "......#..#......",
  "......#..#......",
  "......#..#......",
  "......#oo#......",
  "......#oo#......",
  "......#oo#......",
  "......#oo#......",
  "......#oo#......",
  "......####......",
  "....########....",
  "....#......#....",
  "....########....",
 ],
 "cups": [
  ".....................",
  ".....................",
  ".....................",
  "..ooo....ooo....ooo..",
  "..ooo....ooo....ooo..",
  "..ooo....ooo....ooo..",
  ".ooooo..ooooo..ooooo.",
  ".ooooo..ooooo..ooooo.",
  "#####################",
  ".....................",
  "........#####........",
  ".....................",
 ],
 "login": [
  "................",
  ".........#####..",
  ".....####....#..",
  ".####........#..",
  ".#..........#...",
  ".#.........#....",
  ".#.....####.....",
  ".######.........",
  "................",
  "................",
  ".oooooooooooooo.",
  ".oooooooooooooo.",
  "................",
 ],
 "password": [
  "################",
  "#..............#",
  "#.#.#.#.#.#.#..#",
  "#..............#",
  "################",
  "................",
  "...oo......oo...",
  "....oo....oo....",
  ".....oo..oo.....",
  "......oooo......",
  ".....oo..oo.....",
  "....oo....oo....",
  "...oo......oo...",
 ],
}

def svg(name, label):
    rows = ICONS[name]; h = len(rows); w = len(rows[0])
    ink, acc = [], []
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c == "#": ink.append(f"M{x} {y}h1v1h-1z")
            elif c == "o": acc.append(f"M{x} {y}h1v1h-1z")
    return (f'<svg class="px" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" shape-rendering="crispEdges">'
            f'<path class="px-ink" d="{"".join(ink)}"/><path class="px-acc" d="{"".join(acc)}"/></svg>')

LABELS = {"pump": "Pixel air pump", "cups": "Three pixel cups", "login": "A tipped-over login box", "password": "A password field with an X"}
here = pathlib.Path(__file__).parent
for src in here.glob("*/*.src.html"):
    out = re.sub(r"\{\{ICON:(\w+)\}\}", lambda m: svg(m[1], LABELS[m[1]]), src.read_text(encoding="utf-8"))
    src.with_name(src.name.replace(".src", "")).write_text(out, encoding="utf-8")
    print("built", src.with_name(src.name.replace(".src", "")))
