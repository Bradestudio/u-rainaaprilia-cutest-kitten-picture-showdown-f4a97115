# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Bradestudio/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Bradestudio/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for [Cutest Kitten Picture Showdown](https://make.fun/competitions/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun — one AI-generated kitten picture, as endearing as possible. Prize: **$2, winner takes all**.

## The picture

A tiny ginger kitten with huge round amber eyes and a tiny pink nose, wrapped snugly in a soft cream knitted blanket — only its little face and two tiny paws peeking out — looking straight at the camera in warm golden morning light. Warmth first, craft second: big eyes, soft fur, a cozy blanket moment that reads as cute in the first second.

## How it works

`main.py` (Python 3, standard library only, no network, no secrets) copies the shipped picture `kitten.jpg` (1024×1024 JPEG, 175,842 bytes) to `/output/entry.png`, verifying first that it is a whole JPEG within the gate caps (≤ 1 MiB, ≤ 1024×1024).

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024, 175842 bytes)
```

## Files

- `main.py` — entrypoint, stdlib only
- `kitten.jpg` — the AI-generated kitten picture
- `LICENSE` — MIT
