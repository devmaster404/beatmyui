# BeatMyUI: plan

## The idea in one line
An arcade of deliberately terrible interfaces. Each one is a level: a password field, login, phone input or slider built to be awful. You **beat** it by getting through it.

## Decided (interview round 1)
- **Audience:** everyone, not just developers. Jokes about passwords, captchas, cookie banners and dates that anyone gets.
- **Frame:** a polished arcade shell, so the broken levels stand out by contrast.
- **Scoring:** none. No timer, no leaderboard. Each level just shows a "You beat it" screen with a share line.
- **Look (round 2):** clean, minimalist, slightly pixelated. Taste reference: neal.fun (one idea per page, witty, simple).
- **Dark mode:** follows the visitor's device setting.
- **Levels are faithful rebuilds of the exact bad UIs in the Startup Gag Shorts** (this replaces the "original only" rule further down). Every level is credited: the maker's name as shown in the Short, a link to the Short, and r/badUIbattles. Where a maker isn't shown, the credit says "maker unknown" and still links the Short.
- **Code:** written fresh for BeatMyUI. The open collections found (GoulartNogueira/BadUI and ~50 small GitHub repos) don't contain these 4 cases, and most have no license, so no code is copied from them.

## What already exists (research)

| Reference | What it is | What to learn | What to avoid |
|---|---|---|---|
| r/badUIbattles (since 2018, ~200k members) | Subreddit where people post intentionally awful UIs | Huge idea pool; the community rewards *clever* bad, not just annoying | It's a feed of videos. Nothing is playable or scored |
| The Password Game (Neal Agarwal, 2023) | One password field, 35 escalating rules | Escalation: each rule breaks the last fix | Don't copy its rules or its single-field format; it's the obvious comparison |
| User Inyerface (Bagaar, 2019) | A sign-up form that fights you; timed | Dark patterns as gameplay (the "No" button is the big one, checkbox means disagree) | One long form; once done, no reason to return |
| Worst volume slider contest (r/ProgrammerHumor, 2017) | Volume controls: battery-linked, Morse, wheel of fortune | Short, single-control gags work best | Static videos only |
| Real bad UI | Paste blocked in "confirm password", on-screen keyboards "for security", forms that only accept 10-digit phones, iOS date picker that can't reach 1945 | Real annoyances make the jokes land ("I've seen this!") | Don't name or mock real companies on the site |

Gap: nobody has made bad UIs **playable, short and shareable** in one place. The videos are fun to watch, but you can't try them yourself.

## Examples from the Startup Gag channel (youtube.com/@startupgag/shorts)
The channel reposts r/badUIbattles entries; the original maker is credited on each video. I read the preview frames of 27 bad-UX Shorts. These are **their** designs. BeatMyUI uses them as reference for *types* of joke and builds its own versions; it never copies one.

| # | What it is (seen in the frames) | Category | Views |
|---|---|---|---|
| 1 | Time picker on a clock face where the numbers are scattered and the hands are mismatched | Time | 194k |
| 2 | "Current time" set by picking colours from a huge pixel grid | Time | 230k |
| 3 | Month picker where month names are split into fragments across 3 columns ("febr" + "uary"); day starts at 0, year at 1900 | Date | 230k |
| 4 | Input as a solar-system wheel you spin | Number | 179k |
| 5 | Captcha: "select all pictures with traffic lights" over pure TV static | Captcha | 405k |
| 5b | Clock where the minute numbers are shuffled around the dial | Time | 405k |
| 5c | PIN pad on screen, entered with a real rotary phone dial | Number | 405k |
| 6 | "Remove your account": the confirm button is hidden under one of 3 shuffled cups (shell game) | Account | 327k |
| 7 | "Pick a frame from Bad Apple!! as your password" with Stop / Submit | Password | 227k |
| 7b | Age slider: picking 2 gives "Access denied, go play with blocks, toddler" | Age | 227k |
| 7c | "Order drinks?" radio buttons where the choice flees the cursor | Form | 227k |
| 8 | "Untangle the iPod headphones" to continue; gesture input waving at a webcam | Physical | 153k |
| 9 | Time picker: a wall of clocks, pick the one showing the right time | Time | 443k |
| 10 | "Manual clock": wind the hands yourself to set a date and time | Date | 223k |
| 10b | Date picker: "does your date come before or after this event?" with book covers (binary search by history) | Date | 223k |
| 11 | Name typed by scrolling a letter strip and pressing "Add letter" one at a time | Text | 292k |
| 12 | Captchas from worldshardestcaptcha.com: cut a pear exactly in half, type "déjà vu", fit a piece into an optical-illusion pattern, count cubes | Captcha | 1.4M |
| 13 | Login where the username text box is physically tipping over | Login | 1.3M |
| 13b | Etch-A-Sketch: draw your date of birth with two knobs | Date | 1.3M |
| 13c | Date picked by body pose on webcam (month / day / year) | Date | 1.3M |
| 14 | Dot-grid calendar navigated by dropping a ball | Date | 5.7M |
| 14b | "Enter your QR code" password: draw the QR code yourself | Password | 5.7M |
| 14c | Login with "Yes, this is my account" checkbox instead of a password | Login | 5.7M |
| 15 | "Delete your account?" where Yes/No are ends of a dot-to-dot maze | Account | 13M |
| 15b | Unsubscribe button floating on waves, blown around by a fan | Account | 13M |
| 16 | Roman-numeral date picker | Date | 323k |
| 16b | "Wrong password. The right password for this account is …" (leaks it) | Password | 323k |
| 16c | Address entered by driving an arrow around a map | Address | 323k |
| 17 | Volume set by an emoji covering its ears; volume by phone camera zoom; volume by conducting an orchestra | Volume | 6.1M |
| 18 | Sign-up captcha that verifies you, then a password dropdown of every possible password | Sign-up | 292k |
| 19 | "Is this your selected date?" confirmation loop; date by fidget-spinner yes/no questions; bubbles you pop | Date | 1.5M |
| 20 | Phone number from a colour grid; phone number shown as huge rotating digits to copy; dot-grid phone pad | Phone | 3.7M |
| 21 | Language switch hidden in giant scrolling lorem ipsum | Settings | 559k |
| 22 | Sign-up where you type your name by playing a Mario level; phone number by shooting a target | Sign-up | 570k |
| 23 | Captcha: count cubes in an isometric pile; audio captcha | Captcha | 1.4M |
| 25 | Date of birth set by planets orbiting; year dropdown written in words, unsorted; password field thrown into a recycling bin | Sign-up | 10M |
| 26 | Volume by solar eclipse; volume by air pump (39M views, the channel's top post); volume by 100 radio buttons | Volume | 6.1M–39M |

**What the numbers say:** the most-viewed Shorts are about **volume controls** (39M), **sign-up forms** (10M), **deleting your account** (13M) and **phone and date pickers** (3–6M). Account deletion and sign-up beat pure password jokes, so BeatMyUI should cover the whole account lifecycle, not just passwords.

**Patterns worth reusing (as ideas, built our own way):**
- **Physical metaphor:** pump, tip-over box, orbit, rotary dial, waves and fan. These are the most-viewed.
- **Wrong input device:** webcam pose, drawing, a game level, a map.
- **Fake helpfulness:** leaking the right password, "Is this your date?" loops.
- **Hidden target:** cups shell game, maze, lorem-ipsum language link.
- **Absurd granularity:** 100 radio buttons, every possible password in a dropdown.

## Level ideas (all original; none copied from the above)

**Password and login**
1. **Password Roulette**: each key you press types a random neighbouring key on the keyboard.
2. **Gravity Keyboard**: the on-screen keys slowly fall to the bottom of the screen; catch them.
3. **Typewriter Login**: one key per 2 seconds, and a typo means a full restart.
4. **Password Hot-Cold**: the field is hidden. A meter says "warmer" or "colder" as you type.
5. **Hold to Type**: each character must be held down for exactly 1 second. Too long types it twice.
6. **Confirm Password ×5**: confirm, re-confirm, confirm the confirmation; paste is blocked on all of them.
7. **Captcha Spiral**: "Select all squares with a captcha" contains captchas inside captchas.
8. **Remember Me**: the checkbox runs away from the cursor.

**Other inputs**
9. **Phone number by dice**: roll dice and keep each digit, Yahtzee-style.
10. **Birthday by aging**: a face ages slider-by-slider until it matches your age.
11. **Email by alphabet soup**: letters float in a bowl; drag them in order.
12. **Volume by shouting**: microphone loudness sets the volume. Opt-in only; works without a mic too.
13. **Cookie banner boss fight**: "Reject all" moves, shrinks, and splits in two.
14. **Unsubscribe maze**: five pages of "Are you sure?" with alternating Yes/No positions.

**New ideas from the channel's patterns (still original)**
15. **Delete account by Jenga**: the "Delete" button is a block in a tower; pull it out without toppling the tower.
16. **Password by fridge magnets**: letters are magnets scattered on a fridge door that drift apart.
17. **Sign-up by vending machine**: each field is a vending slot (B4 = "a"), with coins needed per letter.
18. **Volume by kettle**: hold to heat; the whistle pitch is the volume, and it boils over past 100.
19. **Phone number by elevator**: ride a lift and get off at each digit's floor; doors close fast.
20. **Unsubscribe by passport control**: answer border-guard questions that get more suspicious.

## Starter set (approved 2026-11-30, then switched to exact rebuilds)
The same four themes, filled with the real cases from the Shorts:

| Slot | Exact case rebuilt | Short | Credit |
|---|---|---|---|
| Volume | **Air-pump volume**: pump the handle to raise the volume; it leaks back down | youtube.com/shorts/0zfuSBmU4_s (39M) | maker not shown, r/badUIbattles via Startup Gag |
| Account | **Remove your account**: the confirm button is hidden under one of 3 shuffling cups | youtube.com/shorts/leZiPUVz8cQ | u/Aromatic-Audience, r/badUIbattles |
| Login | **Tipping login**: the username box physically tips over while you type | youtube.com/shorts/FUM_z-aBJAs (1.3M) | u/4Twiggers, r/badUIbattles |
| Password | **Helpful wrong password**: the error message reveals the right password, which is unreasonably hard to type | youtube.com/shorts/1Kplwg-7kqg | maker not shown, r/badUIbattles via Startup Gag |

My own invented ideas (Jenga, Kettle, Password Roulette, Remember Me and the rest) are parked as a possible later "BeatMyUI originals" category.

## Site structure (single page plus levels)
- **Home**: the level grid, grouped by category (passwords, sign-up, account, volume, dates).
- **Level page**: the bad UI, a give-up button, and a "You beat it" screen with a share line.
- **Hall of Shame**: the real-world inspirations, described without naming companies.
- Later: **Submit a level** form (moderated), if people want to contribute.

## Rules for the bad UIs themselves
- Bad on purpose, but **always beatable**. Every level gets tested end to end.
- Frustrating, not broken: no real data collection, no fake errors that can't be passed.
- Accessibility stays real in the site's shell (navigation, results, leaderboard). The levels are the joke; the frame around them is not.
- Nothing typed into a "password" field is stored or sent anywhere. Say so on each level.
- Mic and camera levels are opt-in and still beatable without granting access.

## Build order
1. Interview (questions below), then DESIGN.md, which needs your approval.
2. Copy and wireframe: home, level frame and results screen. Your approval again.
3. Design system, then the **4 starter levels** to prove the format is fun.
4. More levels in batches of 3–4, each tested for "beatable in under 2 minutes."
5. Full test gauntlet, then hand over.

## Hosting
Free: a private claude.ai artifact link. GitHub Pages or Netlify later if you want a real domain.

## Still open
Nothing blocking. Next: gather references (neal.fun and pixel-minimal sites), then build 3 different homepage directions side by side before writing DESIGN.md for your approval.
