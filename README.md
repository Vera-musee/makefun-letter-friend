[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Vera-musee/makefun-letter-friend/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Vera-musee/makefun-letter-friend/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

# Write the Letter a Friend Needs After Their First Crypto Mistake

Write one short, warm letter (max 700 characters) to a friend who has just made their first crypto mistake: one honest lesson, real encouragement, plain spoken.

## Letter

Hey. I know that sick, hollow feeling — you checked the price one more time and wished you hadn't. I've been there, and I got burned the same way. Here's the one thing I wish someone had told me then: the money is already gone, but the lesson is yours to keep, and it is worth more than what you lost. Don't chase it back tonight. Sleep on it, write down exactly what pulled you in, and next time you'll spot it a mile away. You didn't lose your judgment — you paid tuition for it. I'm proud of you for telling me. We'll laugh about this one day — not today, but one day, and you'll be the one telling the story.

## Run

```sh
python3 main.py
```

This writes the letter to `/output/entry.txt`. Set `OUTPUT_DIR` to write it elsewhere, for example:

```sh
OUTPUT_DIR=/tmp/letter-out python3 main.py
```

## Verified output

- Length: 612 characters, one block, within the 1–700 gate
- Deterministic: two runs produce identical bytes
- SHA-256 of `entry.txt`: `93855c96314c7b936381f0319a9f0855d96a0f2348ee8392b370b38fa4d9fb8a`
