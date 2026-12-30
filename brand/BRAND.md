# Sockeye brand kit and design system

A sockeye salmon made of live cells. It leaves and comes back to where it started, like everything on this board.

## The mark
A red salmon with a green head, in cells, on the blue board. It fills the tile. No text. `python3 scripts/icon.py` draws every size.

- `../Sockeye.icon` is the source of truth (Icon Composer). Light and dark fills are set in it.
- `../icon.svg` is the flat copy for READMEs (shown at 80 px). `icon-1024.png` is the App Store icon, no alpha.
- `mark.svg` is the glyph alone in `currentColor` for your own background.
- Clear space equal to the width of the glyph's thickest stroke. Smallest size 16 px.

## Colour
| Role | Value |
|---|---|
| Accent | `#1d5bd6` light, `#5b8cff` dark |
| Accent deep (links, pressed) | `#1646a8` |
| Gradient top | `#5b8cff` |
| Text | `#1d1d1f` light, `#f5f5f7` dark |
| Background | `#ffffff` light, `#111111` dark |
| Surface | `#f5f5f7` light, `#1c1c1e` dark |
| Board grid | hairline `#e5e5ea` light, `#2c2c2e` dark; live cells are the accent |

The accent is for actions, links and the water in the icon. The salmon's red and green belong to the icon only. Never brown, beige, purple or teal.

## Type
The system font: `-apple-system, BlinkMacSystemFont, "SF Pro Text", Lato, "Helvetica Neue", Helvetica, Arial, sans-serif`. Scale 34/41 bold, 22/28, 17/24, 15/20, 13/18.

## Space and shape
- Space on the 8 point grid: 4, 8, 12, 16, 24, 32, 48. Side margin 20. Reading column 680.
- Radii: cards 28, grouped lists 20, controls fully round, icon 22 percent.
- Controls are 48 points tall capsules, one height in a row. Focus is a 4 point ring at 30 percent accent.
- Motion is 0.2 s ease and honours reduced motion.

The live page is [sockeye.jaybulb.com/brand](https://sockeye.jaybulb.com/brand/). `tokens.css` holds the app's accent. Everything else comes from the shared token file.
