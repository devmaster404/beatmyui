<p align="center">
  <a href="https://beatmyui.pages.dev">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/wordmark-dark.png" />
    <img src=".github/readme/wordmark.png" alt="BeatMyUI" width="340" />
  </picture>
  </a>
</p>

<p align="center"><em>Three directions, one bake-off.</em></p>

<p align="center">
  <a href="https://beatmyui.pages.dev"><img src="https://img.shields.io/badge/live-beatmyui.pages.dev-24292f?style=flat" alt="live: beatmyui.pages.dev" /></a>
  &nbsp;
  <a href="https://pages.cloudflare.com"><img src="https://img.shields.io/badge/hosted%20on-Cloudflare%20Pages-f38020?style=flat" alt="hosted on: Cloudflare Pages" /></a>
  &nbsp;
  <a href="https://github.com/devmaster404/beatmyui/actions/workflows/deploy.yml"><img src="https://github.com/devmaster404/beatmyui/actions/workflows/deploy.yml/badge.svg" alt="Deploy" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/concept-preview-24292f?style=flat" alt="concept: preview" />
  &nbsp;
  <img src="https://img.shields.io/badge/noindex-yes-24292f?style=flat" alt="noindex: yes" />
</p>

<p align="center">
  <a href="https://beatmyui.pages.dev">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-dark.jpg" />
    <img src=".github/readme/hero.jpg" alt="BeatMyUI homepage" width="100%" />
  </picture>
  </a>
</p>

**BeatMyUI** is a game of deliberately awkward interfaces you have to beat. This repo holds the design bake-off: three complete homepage directions, each with its own tokens, type pairing, shape language and layout, all sharing the same verified content and following the device’s light or dark setting.

<table>
  <tr>
    <td width="50%"><img src=".github/readme/desktop-1.jpg" alt="BeatMyUI on desktop" /></td>
    <td width="50%"><img src=".github/readme/desktop-2.jpg" alt="BeatMyUI on desktop, further down" /></td>
  </tr>
</table>
<p align="center">
  <img src=".github/readme/phone-1.jpg" alt="BeatMyUI on a phone" width="24%" />
  &nbsp;&nbsp;
  <img src=".github/readme/phone-2.jpg" alt="BeatMyUI on a phone, further down" width="24%" />
</p>

## Try it

**[beatmyui.pages.dev](https://beatmyui.pages.dev)**, free, in any browser.

<details>
<summary>Run it locally</summary>

```bash
cd site
python build.py
npx serve .
```

</details>

## How it works

1. **Arcade Ledger** is a pixelated toy shelf: tiles with 2px ink borders and a hard offset shadow, Pixelify Sans for display, one cabinet-red accent.
2. **Error Museum** frames each level like an exhibit.
3. **System One** is a calm system-UI take.
4. **One build script.** `site/build.py` turns each `index.src.html` and `design-system.src.html` into the published pages.

## The pieces

| Path | What it is |
| --- | --- |
| `site/compare.html` | All three side by side (also the homepage). |
| `site/<direction>/` | Each direction’s homepage, design-system page, tokens and styles. |
| `DESIGN.md`, `copy.md`, `plan.md` | The brief, the copy and the build plan. |

## Deploys

Every push to `main` runs [`deploy.yml`](.github/workflows/deploy.yml), which publishes it to the `beatmyui` Cloudflare Pages project with Wrangler. The site lives at [beatmyui.pages.dev](https://beatmyui.pages.dev).

## Common Questions

**Is this the finished game?**  
Not yet. It is the direction bake-off that comes before the build, so the preview is marked noindex.

<sub>Made by RTX Studios. More: [Days Until](https://github.com/devmaster404/days-until) · [App Dock](https://github.com/devmaster404/app-dock) · [By The Second](https://github.com/devmaster404/bythesecond) · [Higher or Lower](https://github.com/devmaster404/higherorlower) · [Inflation Time Machine](https://github.com/devmaster404/inflationtime) · [Laptop Finder](https://github.com/devmaster404/laptopfinder) · [PC Build Planner](https://github.com/devmaster404/pcbuildplanner) · [Rigscope](https://github.com/devmaster404/rigscope) · [Salary Compare](https://github.com/devmaster404/salarycompare) · [The Cage](https://github.com/devmaster404/thecage) · [Who Knows](https://github.com/devmaster404/whoknows-app).</sub>
