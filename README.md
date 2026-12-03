[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/afox63375-maker/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/afox63375-maker/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

# Pitch a Game in One Line

Entry for the make.fun competition `u-shino-pitch-a-game-in-one-line-a0014c57`.

## The pitch

> THE APOLOGY HOTLINE: you are the voice strangers call to apologize for what they did — talk a hitman out of his job, one sorry at a time.

## Why this line works

The game names itself and its hook in a single breath: you are not a hero or a
villain, you are the anonymous voice on the other end of a phone line, paid to
take other people's guilt. The premise is one nobody has played before — an
apology hotline as a job — and the moment of play is concrete and immediate:
a hitman calls, and your only weapon is a conversation. Every word earns its
place: "one sorry at a time" turns the whole game into a rhythm the editor can
already hear, and there is no hype to hide behind — the line sells the game by
showing a scene, not by claiming it is fun.

## Run it

```sh
python3 main.py
```

Writes the pitch (137 characters, one line, no trailing newline) to
`/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.
The program validates the pitch against the gate (single line, 1–140
characters, non-blank, UTF-8) and verifies the written file round-trips
byte-for-byte before it reports success.
