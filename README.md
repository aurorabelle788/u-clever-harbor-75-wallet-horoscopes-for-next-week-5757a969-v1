# Wallet Horoscopes for Next Week

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/aurorabelle788/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969-v1/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/aurorabelle788/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969-v1/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

One line, at most 20 words: next week's horoscope for a crypto wallet, judged by a tired degen for the funniest line that still rings painfully true.

[Bounty on make.fun](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

## The entry

> Next week your wallet's moon is in Dust: your tokens will be worth less than the button to sell them.

The line inverts the horoscope form itself: a wallet's moon is not in a sign, it is in Dust — the state every degen wallet's small tokens end up in. The punchline is the literal truth of dust: the tokens are worth less than the button that would sell them.

## Run

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, or `$MAKEFUN_OUTPUT_DIR/entry.txt` outside the grader's container:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program self-checks the gate before writing: 1–140 characters, at most 20 words, one non-blank line. The text is fixed, so both grading runs see the identical entry, byte for byte.
