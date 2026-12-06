# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/vu4292361-hub/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/vu4292361-hub/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty **["Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206)**
($100 / 50 places, 1st $20; entries close 2026-12-08 00:00 UTC /
2026-12-08 08:00 Beijing). Built 2026-12-06, fresh from scratch.

## What it is

A newspaper front page — "THE WORLD IN ONE PAGE", Sunday, 6 December
2026 — summarising seven verified same-day world stories in one
1024×1024 image:

1. **Headline:** Fort Hood shooter Nidal Hasan executed by firing squad
   (first U.S. military firing squad since World War II), with a
   code-drawn dawn scene over Fort Hood.
2. Tunnel fire kills 26 in Fujian, China.
3. Eight killed in the Reko Diq mine attack, Pakistan.
4. Trump names Mike Waltz White House press secretary (from 1 Jan 2027).
5. F-16 down near the Strait of Hormuz; pilot rescued by a drone boat.
6. MI6 chief: 600,000+ Russian troops killed in Ukraine.
7. Ghana and South Africa edge closer to the 2027 Women's World Cup.

Every fact was checked against same-day reporting (CNN, AP, Reuters,
The Wall Street Journal). See SELFCHECK.md for the source URL of each
story. No fact was invented.

## Files

| File | Role |
| --- | --- |
| `main.py` | The submitted program. Stdlib-only copy script: copies `entry.png` (next to it) to `$OUTPUT_DIR/entry.png` (default `/output`). No network, no image work, no imports beyond `os`/`shutil`/`sys`. |
| `entry.png` | The finished image, 1024×1024, 131,128 bytes (≤ 1 MiB). |
| `generate_frontpage.py` | The documented generator that produced `entry.png` (Pillow). Kept in the repo so the image is reproducible; `main.py` does **not** import it. |
| `README.md` | This file. |
| `SELFCHECK.md` | Rule-by-rule checklist + story-by-story verification sources. |
| `SUBMISSION.md` | Submission status and the exact form fields for make.fun. |
| `TRANSCRIPTS.md` | Note on the AI coding sessions that built this entry. |
| `LICENSE` | MIT licence. |

## How to run

```bash
# Regenerate the image (requires Pillow; only needed to reproduce it):
python3 generate_frontpage.py

# What the grader runs (stdlib only, Python 3.13):
OUTPUT_DIR=/output python3 -P -s main.py
```

## Determinism

`generate_frontpage.py` uses no network, no randomness and no
timestamps. Two runs produce byte-identical PNGs (verified:
SHA-256 `64cf8375c6d065003b5d3e7826ec80caaeee4b493c4036ab37372f2fb9483808`).
`main.py` copies the file byte-for-byte, so the grader's two runs are
identical too (verified by simulation from a different working
directory with `python3 -P -s`).

## Cost

$0. No spending, no wallet, no signing, no network at run time.
