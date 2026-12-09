# BeatMyUI DESIGN.md

Direction: **System One, less pixelated** (chosen 2026-11-30, after a blind 3-way bake-off: System One 7.04, Arcade Ledger 6.96, Error Museum 6.92).

## Concept
A calm, clean desktop computer where every famously bad UI is a program you open. The OS metaphor carries the joke; the craft stays quiet so the broken levels are the only loud thing on screen. Pixel art is the seasoning, not the meal.

**Signature moment:** clicking a level icon opens it as a window that grows from the icon (origin-aware), with a title bar like `pump.exe`. Beating it shows a small system dialog: "You beat pump.exe."

## What changed from the bake-off version (owner + critic fold-ins)
- **Less pixelated (owner):** headings move from Silkscreen to **Schibsted Grotesk** (clean grotesk, mixed case). Silkscreen survives only in window titles and tiny system labels, at normal tracking. The dither wallpaper drops to a barely-visible 2px texture at under 6% contrast.
- **Hierarchy (judge, owner):** only levels and the hero are windows. House rules and credits sit directly on the desktop as plain content, so windows always mean "something you can open."
- **No duplicate icons (visitor, owner):** the hero's desktop icons ARE the level picker. The level section below repeats them as larger windows with descriptions, for people who scroll.
- **From Arcade Ledger:** compact phone layout and a tactile press on buttons (1px sink).
- **From Error Museum:** bigger pixel icons (96px desktop, 72px phone) and a clear type hierarchy.
- **Bugs to not repeat:** no slashed zero (no monospace for numbers), a gap between CTA row and proof line, equal-width phone buttons.

## Tokens (the single source is `design/system-one/tokens.css`)
| Role | Light | Dark |
|---|---|---|
| Desktop (bg) | #ececE8 + 2px texture | #0b0b0b + texture |
| Window (surface) | #fbfbf8 | #171716 |
| Ink | #0e0e0e | #f2f2ee |
| Muted ink | #4a4a47 | #a9a9a3 |
| Line | ink, 2px | moon, 2px |
| Accent (selection blue) | #2440e6 | #8fa0ff |

- **Type:** Schibsted Grotesk 600/800 for headings; Atkinson Hyperlegible 400/700 for body (16px phone floor, 17px desktop); Silkscreen 400 for window titles only (11 to 13px). Scale: caption 13, small 15, body 17, lead 19, h3 20, h2 32 to 40, h1 40 to 64 (clamp).
- **Space:** 4, 8, 12, 16, 24, 32, 48, 64, 96. Sections 96 desktop, 64 phone.
- **Shape:** square corners everywhere (radius 0), 2px lines, windows get a 6px hard shadow. One radius rule, no exceptions.
- **Accent:** blue is for primary buttons, selection and focus only.
- **Dark mode:** follows the device; every pair re-measured (rule 4.4/45).

## Components
Menu bar (sticky, 48px), window (title bar, close box, body), desktop icon (pixel icon + label, selected state = blue label), level window card, primary/secondary button, system dialog (beat / gave up), credits table, house-rules list, suggest form (all states), toast ("Link copied"), phone dock.

## Motion (budget)
One signature: window open from icon, 220ms ease-out scale 0.96 to 1 + opacity. Close 160ms. Button press 100ms. Nothing loops on the shell. Reduced motion: windows appear instantly. The levels themselves may animate (that is the joke) but each has a reduced-motion path that keeps it beatable.

## Imagery
No photos. Pixel icons drawn from ASCII maps, rendered as crisp SVG; one per level.

## Anti-goals
No leaderboard, timer or score. No fake stats. No dark patterns in the shell (the levels are the only dark patterns, and they are labelled as jokes). Nothing typed is sent anywhere. No copying of original code.
