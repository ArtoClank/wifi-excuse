# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/ArtoClank/wifi-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/ArtoClank/wifi-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

An entry for the make.fun bounty
[The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef):
one funny line, at most 200 characters, giving the router's excuse
for dropping the connection in the router's own voice.

The excuse blames an exhausted pool of IP addresses: an old phone,
three tablets, and a printer nobody admits owning took the last
ones, so the router had none left for you and dropped you instead.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it. For local
testing, pass an output path instead:

```sh
python3 main.py /tmp/entry.txt
```

Standard library only and deterministic: every run writes the same
single line, creating the output directory if it is missing.
