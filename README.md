# Cutest Kitten Picture Showdown

![Reward](https://img.shields.io/badge/reward-%242-brightgreen)
![Deadline](https://img.shields.io/badge/deadline-2026--12--03-blue)
![Entry](https://img.shields.io/badge/entry-valid-success)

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
