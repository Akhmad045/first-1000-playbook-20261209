[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Akhmad045/first-1000-playbook-20261209/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Akhmad045/first-1000-playbook-20261209/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
`u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`: one short plan
for making $1,000 in the first week with an AI agent. Referral code:
`4g7knchf`.

## The plan

> Sell AI-built lead lists to real estate agents. The agent pulls expired listings and for-sale-by-owners from Zillow and county records, verifies 200 phone numbers per city, and writes a 3-email follow-up sequence for them. Price: $200 per list ($1 per lead), paid by Stripe before delivery. Cost to start: $0 - free AI chat, Zillow, Google Sheets. Day 1: build a free 50-lead sample for one city. Days 2-3: DM 150 agents on Instagram with their city's sample. Expect ~20 replies and 7 buyers: 7 x $200 = $1,400, minus ~$43 Stripe fees = $1,357 - even one $200 refund still leaves $1,157. Days 4-7: deliver 1-2 lists a day. Start today: build the 50-lead sample.

Why this plan: it needs only 7 buyers (a 4.7% close rate on 150 DMs), the
price is justified per lead ($1 per verified lead), the arithmetic survives
both Stripe fees and a full $200 refund, the buyers are cash-rich (agents
earn commission per deal), the agent does real work (pull records, verify
200 numbers, write the sequence), and it is day-by-day with a free sample as
the conversion proof and a first action for today. Thirteen variants were
drafted and pairwise-compared against the judge brief; the full list and the
comparison are in the header comment of `main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single plan — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test checks the gate: one text, 1–900 characters, not
whitespace-only, no trailing newline, plus a freshness check (the picked
plan differs from all twelve other variants and was drafted inside this
bounty window, 2026-12-09–2026-12-10) and a completeness guard (service,
buyer, price, channel, $0 startup cost, day-by-day path, fees, first
action all present). It then prints the character/byte counts and the
sha256 of the output bytes.

Latest self-test result (run 2026-12-09 ~08:50 WIB):

```
SELF-TEST PASSED
entry: Sell AI-built lead lists to real estate agents. The agent pulls expired listings and for-sale-by-owners from Zillow and county records, verifies 200 phone numbers per city, and writes a 3-email follow-up sequence for them. Price: $200 per list ($1 per lead), paid by Stripe before delivery. Cost to start: $0 - free AI chat, Zillow, Google Sheets. Day 1: build a free 50-lead sample for one city. Days 2-3: DM 150 agents on Instagram with their city's sample. Expect ~20 replies and 7 buyers: 7 x $200 = $1,400, minus ~$43 Stripe fees = $1,357 - even one $200 refund still leaves $1,157. Days 4-7: deliver 1-2 lists a day. Start today: build the 50-lead sample.
characters: 661
bytes: 661
sha256: a623eec31ca7f1c6f84f4e1eb52f3fdac47c47428b0aa0c11dd61f31b3710056
```
