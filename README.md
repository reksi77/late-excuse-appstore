# late-excuse-appstore

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reksi77/late-excuse-appstore/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reksi77/late-excuse-appstore/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for the make.fun bounty
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

The bounty asks for the funniest excuse for being late to work, and its
judge brief asks for an App Store description for a mobile app. So the
entry is a store listing for **Blame the Bus**, a fictional app that
writes a funny, send-ready excuse matched to exactly how late you are:
a minutes-late slider scales the story (five minutes earns a stuck
elevator, forty earns a bus that never showed), a tone picker sets how
you sound to your boss, and a never-repeat log stops you blaming the
same train twice.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the standard library. It validates that the text is
1–500 characters and not only white space, creates `/output` if needed
(set `OUTPUT_DIR` to write elsewhere for a local run), writes the text
to `entry.txt` as UTF-8 with no trailing newline, then reads the file
back and verifies it matches.
