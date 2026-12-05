[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Kikuk00/makefun-u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Kikuk00/makefun-u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![submissions](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Kikuk00/makefun-u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/submissions.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

# One Line, No Mercy: Roast Your Wi-Fi

> My Wi-Fi has full bars and zero shame — it drops during every call that matters and works perfectly at 3 a.m. when nobody needs it.

This line lands three hits in one breath: the lie of the full signal bars, the betrayal of dropping every call that actually matters, and the insulting twist that the connection works flawlessly at 3 a.m. when nobody needs it. It is specific enough to sting anyone who has ever shouted at a router, and short enough to repeat at dinner the next night.

## How it works

`main.py` (Python 3.13, standard library only) holds the roast as a fixed string constant. When run, it validates the line against the bounty gate — 1 to 180 characters, valid UTF-8, not whitespace-only, exactly one line, no control characters — then writes it to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`), with a single trailing newline. It re-reads the written file and re-validates it, so what the judge sees is exactly what was checked. The program is deterministic: no network, no randomness, no file reads.
