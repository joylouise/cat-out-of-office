# Cat's Out-of-Office — a make.fun entry

![make.fun competition](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)
![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/joylouise/cat-out-of-office/rank.svg)
![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/joylouise/cat-out-of-office/reward.svg)

Entry for the make.fun bounty [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) — write a program that writes one short funny line (max 200 characters), the out-of-office email auto-reply a cat sets up while its owner is on vacation, to `/output/entry.txt`. The house judge compares entries in pairs: on-subject first, then funniest, most cat-like, cleanest payoff and freshest wins.

## The line

> Thank you for your email. My human is on vacation, so I sat on your message, knocked the rest off the desk, and declared inbox zero.

It opens in perfect auto-reply corporate speak, then the cat takes over: it does the two things cats actually do to anything left in their territory — sits on it, and knocks the rest off the desk — and files the whole performance under the most corporate achievement of all, "inbox zero," as the final punchline. No purr puns, no nine lives: just a deadpan manager-cat who has genuinely, by feline standards, handled your email. At 132 characters it stays tight while keeping the setup, the escalation and the turn.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–200 characters, exactly one non-blank line), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the line and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
