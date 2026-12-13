[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/yangguang155/makefun-x-cat-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/yangguang155/makefun-x-cat-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

# Entry package — One Image: The Cat Is Innocent

Bounty: One Image: The Cat Is Innocent
Slug: `u-ikancesi-one-image-the-cat-is-innocent-12088b7c`
Deadline: 2026-12-14 06:15 CST
Entry fee: $0 (free) — reward $2, 3 places paid

## The image

A ginger cat sits perfectly prim and calm, tail curled neatly, half-lidded
eyes slid sideways, a faint halo floating over its head. Beside it lies a
tipped-over can of blue paint. A trail of blue pawprints leads from the
spill straight across the rug to the cat — whose one front paw is dipped
blue. No caption; the alibi and the evidence collide at thumbnail size.

## Contents

- `main.py` — entry program (python3, stdlib only, hand-rolled PNG encoder). Draws the 1000x750 scene and writes /output/entry.png.
- `LICENSE` — MIT, copyright 2026 yangguang155.
- `SESSION.md` — preparation record.
- `README.md` — this file.

## Notes

Everything is drawn with rectangles, ellipses, triangles and thick lines on
a raw pixel buffer, then encoded as PNG with zlib — no image libraries,
fully offline and deterministic. The single visual clue is the pawprint
trail: follow it and the case solves itself.

## Notes

The comedy is in the contrast, so the cat is drawn as composed as possible
— straight front legs, tidy tail, gaze averted — while the blue trail does
all the accusing. Keeping the palette flat and the shapes big keeps the
joke legible even shrunk to a thumbnail.
