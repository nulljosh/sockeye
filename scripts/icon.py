#!/usr/bin/env python3
"""Draws the Sockeye icon: a salmon made of live cells on a blue board.
Writes icon.svg (rounded tile), brand/icon-1024.png (square) and the fish layer for Sockeye.icon. Needs rsvg-convert."""
import subprocess
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FISH = """
................
................
................
.......DD.......
D....RRRRR......
RD.RRRRRRRRGG...
RRRRRRRRRRRGEGG.
.RRRRRRRRRRGGGGG
.RRRRRRRRRRGG..G
RRRRPPPPPPPGGGG.
RD...PPPPPPGG...
D.....D...D.....
................
................
................
................
""".split()
C = {"R": ("#ff6a4d", "#dd2b1c"), "D": ("#d8301f", "#a81710"), "P": ("#ffa184", "#ef6a4e"), "G": ("#7fa65a", "#47703a"), "E": ("#ffffff", "#ffffff")}
N = 64
defs = "".join(f'<linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for k, (a, b) in C.items())
defs += '<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#5b8cff"/><stop offset="1" stop-color="#1d5bd6"/></linearGradient><filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="18"/></filter>'
cells = [(x, y, k) for y, r in enumerate(FISH) for x, k in enumerate(r) if k != "."]
assert len(FISH) == 16 and all(len(r) == 16 for r in FISH)
shadow = '<g filter="url(#s)" opacity=".5">' + "".join(f'<rect x="{x*N}" y="{y*N+34}" width="{N}" height="{N}" fill="#071a55"/>' for x, y, _ in cells) + "</g>"
body = "".join(f'<rect x="{x*N+2}" y="{y*N+2}" width="60" height="60" rx="9" fill="url(#{k})"/><rect x="{x*N+8}" y="{y*N+6}" width="48" height="7" rx="3.5" fill="#fff" opacity=".28"/>' for x, y, k in cells)
ex, ey = next((x, y) for x, y, k in cells if k == "E")
body += f'<rect x="{ex*N+22}" y="{ey*N+18}" width="32" height="32" rx="6" fill="#111827"/>'
fish = shadow + body
grid = "".join(f'<path d="M{i*N} 0V1024M0 {i*N}H1024" stroke="#fff" stroke-opacity=".16" stroke-width="3"/>' for i in range(1, 16))
svg = lambda inner: f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 1024 1024"><defs>{defs}</defs>{inner}</svg>'
def png(s, out): subprocess.run(["rsvg-convert", "-w", "1024", "-h", "1024", "-o", str(out)], input=s.encode(), check=True)
sea = '<rect width="1024" height="1024" fill="url(#sea)"/>'
(ROOT / "icon.svg").write_text(svg(f'<clipPath id="t"><rect width="1024" height="1024" rx="224"/></clipPath><g clip-path="url(#t)">{sea}{grid}{fish}</g>'))
png(svg(sea + grid + fish), ROOT / "brand/icon-1024.png")
png(svg(grid + fish), ROOT / "Sockeye.icon/Assets/icon.png")
# maskable: launchers crop to a circle, so the fish shrinks into the middle
png(svg(sea + grid + f'<g transform="translate(164 164) scale(.68)">{fish}</g>'), ROOT / "icon-512-maskable.png")
(ROOT / "brand/mark.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="currentColor">' + "".join(f'<rect x="{x*N+3}" y="{y*N+3}" width="58" height="58" rx="8"/>' for x, y, k in cells if k != "E") + "</svg>")
SQ, ROUND = str(ROOT / "brand/icon-1024.png"), str(ROOT / "icon.svg")
# the watch cuts its icon to a circle, so the fish sits a little smaller there
WATCH = str(Path(tempfile.mkdtemp()) / "watch.png")
png(svg(sea + grid + f'<g transform="translate(92 92) scale(.82)">{fish}</g>'), WATCH)
subprocess.run(["magick", str(ROOT / "icon-512-maskable.png"), "-resize", "512x512", str(ROOT / "icon-512-maskable.png")], check=True)
for n in (192, 512):
    subprocess.run(["rsvg-convert", "-w", str(n), "-h", str(n), "-o", str(ROOT / f"icon-{n}.png"), ROUND], check=True)
for f in [*ROOT.glob("watchos/Assets.xcassets/AppIcon.appiconset/*.png"), *ROOT.glob("ios/Assets.xcassets/AppIcon.appiconset/*.png"), *ROOT.glob("macos/Assets.xcassets/AppIcon.appiconset/*.png")]:
    n = subprocess.check_output(["magick", "identify", "-format", "%w", str(f)], text=True)
    subprocess.run(["magick", WATCH if "watchos" in f.parts else SQ, "-resize", f"{n}x{n}", "-alpha", "off", str(f)], check=True)
