# Funniest Screenshot On Your Phone

[![Bounty: Funniest Screenshot On Your Phone](https://img.shields.io/badge/bounty-Funniest%20Screenshot%20On%20Your%20Phone-teal)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![make.fun](https://img.shields.io/badge/make.fun-entry-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A phone screenshot, drawn entirely in code: Budi means to text his girlfriend
and instead sends *"Sayang, semalam luar biasa. Aku masih mikirin kamu."*
into the family group chat — **KELUARGA BESAR**. He deletes a message, too
late. Ibu: *"Budi?? Ini grup keluarga."* Ayah: *"BUDI."* Tante Sari has
already screenshotted it. The joke is the situation itself: the wrong chat,
the deleted message, and a father now typing.

## The image

`entry.png` (576×1024) is drawn deterministically by `render_screenshot.py`
(PIL + DejaVu fonts, shapes only — no photo, no external assets): status bar
with 12% battery, the group header with "Ayah sedang mengetik...", the date
chip, the chat bubbles, the deleted-message notice, and the message bar.

## How it works

`main.ts` copies `entry.png` unchanged to `/output/entry.png`. The output is
deterministic — the same bytes on every run, no clock, no randomness, no
network.

## Run

```sh
python3 render_screenshot.py   # regenerate entry.png (optional)
node main.ts
```

## Entry

- Competition: `u-mfnakmal-funniest-screenshot-on-your-phone-69321c41`
- Gate: `/output/entry.png` must be a whole PNG or JPEG, at most 1 MiB and
  1024×1024 pixels. This image: PNG, 576×1024, ~64 KB.
