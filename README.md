# One Sentence to Grow AgentQuest

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) [![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/galih90/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) [![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/galih90/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun ($10 prize pool, free entry).

## The sentence

> Award a mintable 'Seven-Day Streak' badge the moment a member finishes seven consecutive daily check-ins, so every check-in visibly moves them one step closer to a badge worth claiming.

Why this idea: it ties the two goals together in one loop. The daily check-in becomes the path to a badge, and the badge becomes the reason to check in tomorrow — a buildable change to the existing badge and check-in flow, not a new product.

## How it works

`main.py` prints the sentence to stdout and writes the exact same text to
`/output/entry.txt` (plus a local `entry.txt` copy). The sentence is a
constant, so the program is fully deterministic: no network, no randomness,
no input files. It self-checks the gate (1–240 UTF-8 characters).

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
