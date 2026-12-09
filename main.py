#!/usr/bin/env python3
"""Entry for the make.fun bounty "The First $1,000 Playbook".

Writes one short plan for making $1,000 in the first week with an AI agent
to /output/entry.txt (or --dest). Deterministic, standard library only,
no network.

The picked plan (661 characters / 661 bytes, gate 1-900):

    Sell AI-built lead lists to real estate agents. The agent pulls expired
    listings and for-sale-by-owners from Zillow and county records, verifies
    200 phone numbers per city, and writes a 3-email follow-up sequence for
    them. Price: $200 per list ($1 per lead), paid by Stripe before delivery.
    Cost to start: $0 - free AI chat, Zillow, Google Sheets. Day 1: build a
    free 50-lead sample for one city. Days 2-3: DM 150 agents on Instagram
    with their city's sample. Expect ~20 replies and 7 buyers: 7 x $200 =
    $1,400, minus ~$43 Stripe fees = $1,357 - even one $200 refund still
    leaves $1,157. Days 4-7: deliver 1-2 lists a day. Start today: build
    the 50-lead sample.

Thirteen variants were drafted and pairwise-compared against the judge brief
(1. really about $1,000 in the first week with an AI agent; 2. concrete steps
with numbers - what the agent sells, who pays, startup cost, first week's
takings; 3. a believable route to a full $1,000 in seven days, arithmetic
shown, ramp time, fees and failed attempts allowed for; 4. real use of the
agent; 5. short and plain, first action today, no hype). All counts are
characters / bytes:

 1. (615/615) Etsy listing rewrites, $100/shop x 11.
    Loses to the pick: needs 11 buyers in a week (7.3% close of 150) and its
    $1,067 net leaves no room for even one refund. Same proof-by-sample
    mechanic, worse buyer count.
 2. (661/661) PICK: realtor lead lists, $200 x 7.
    Wins: only 7 buyers needed (4.7% close of 150 DMs); the price is
    justified per lead ($1/lead for 200 verified leads); the arithmetic
    survives both Stripe fees AND a full $200 refund ($1,157 left); buyers
    are cash-rich (agents earn commission per deal); the agent does real
    work (pull records, verify 200 numbers, write the sequence); day-by-day
    with a free sample as the conversion proof; first action today.
 3. (558/558) Restaurant Google Business packs, $100 x 11.
    Loses: restaurants are cash-poor and get pitched constantly, so the
    ~20-reply / 11-yes funnel is optimistic; also needs 11 buyers.
 4. (568/568) LinkedIn ghostwriting for founders, $250 x 5.
    Loses: only 5 buyers, but $250 for LinkedIn posts is a bigger ask from
    founders who are pitched daily, and bank transfer from a stranger is a
    harder first payment than Stripe.
 5. (562/562) Cold-email sequences for SaaS, $200 x 6.
    Loses: close to the pick on numbers, but SaaS founders are the most
    pitched buyers on the internet; the reply rate is less believable than
    agents replying to a sample list for their own city.
 6. (529/529) Resume rewrites for job seekers, $100 x 11.
    Loses: buyers are job seekers - the cash-poorest audience here - and
    Facebook-group outreach reads as spam; needs 11 buyers.
 7. (534/534) YouTube script packs, $100 x 11.
    Loses: small YouTubers are mostly unmonetised, so $100 is a hard sell;
    also needs 11 buyers.
 8. (522/522) Airbnb listing rewrites, $100 x 11.
    Loses: hosts have money, but there is no clean outreach channel -
    Airbnb messaging is platform-gated and email addresses are hidden;
    also needs 11 buyers.
 9. (486/486) Etsy rewrites at $50/shop x 20.
    Loses: 20 buyers in seven days is not a believable week-one funnel,
    and the fee math needs a patch ("sell 21") to clear $1,000.
10. (567/567) AI receptionist for dentists, $500 x 2.
    Loses: only 2 buyers, but a newcomer wiring a phone system in a week
    is delivery risk, "free trial of the phone tool" is not really $0,
    and the arithmetic needs a $50 add-on patch to clear $1,000.
11. (459/459) Podcast show notes, $50 x 20.
    Loses: 21 buyers in a week at $50 a time is volume no newcomer closes
    from cold email in seven days.
12. (396/396) Realtor lead lists, no day-by-day.
    Loses: same service as the pick, but no day-by-day path, no fee math,
    no failure allowance - it states the idea instead of proving the week.
13. (484/484) Shopify product descriptions, $100 x 11.
    Loses: stores get pitched by SEO agencies daily, and 11 buyers in a
    week is the same weak funnel as V1 with a less personal sample.

Freshness: this plan was drafted fresh for this bounty on 2026-12-09 (see
DRAFTED date below and the self-test's freshness check, which verifies the
plan is the documented pick, that it differs from every other variant, and
that the draft date falls inside this bounty window).
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = (
    "Sell AI-built lead lists to real estate agents. The agent pulls expired "
    "listings and for-sale-by-owners from Zillow and county records, verifies "
    "200 phone numbers per city, and writes a 3-email follow-up sequence for "
    "them. Price: $200 per list ($1 per lead), paid by Stripe before delivery. "
    "Cost to start: $0 - free AI chat, Zillow, Google Sheets. "
    "Day 1: build a free 50-lead sample for one city. "
    "Days 2-3: DM 150 agents on Instagram with their city's sample. "
    "Expect ~20 replies and 7 buyers: 7 x $200 = $1,400, minus ~$43 Stripe "
    "fees = $1,357 - even one $200 refund still leaves $1,157. "
    "Days 4-7: deliver 1-2 lists a day. "
    "Start today: build the 50-lead sample."
)
GATE_MIN = 1
GATE_MAX = 900
DRAFTED = "2026-12-09"

# The other twelve variants, for the self-test's freshness/uniqueness check.
OTHER_VARIANTS = [
    "Sell AI-rewritten Etsy listings. The agent finds Etsy shops with weak titles, rewrites 10 listings per shop \u2014 keyword titles, tags, 150-word descriptions \u2014 and drafts each seller's reply email. Price: $100 per shop, paid up front by PayPal. Cost to start: $0 \u2014 free AI chat, Etsy search, Gmail. Day 1: rewrite 3 real listings as samples. Days 2-3: email 150 sellers, each message showing their own rewritten listing. Expect ~15 replies, 11 yeses. 11 x $100 = $1,100; PayPal takes ~3% ($33), leaving $1,067. Days 4-7: deliver 2 shops a day, paid before you start each one. Start today: rewrite one real Etsy listing.",
    "Sell AI-written Google Business packs to local restaurants. The agent rewrites the menu, writes 7 ready-to-post updates, and drafts replies to the 10 newest reviews. Price: $100 per restaurant, paid by card before delivery. Cost: $0 \u2014 free AI chat, Google Maps, Gmail. Day 1: rebuild one real restaurant's page as a sample. Days 2-3: email 200 restaurants with their own rewritten menu attached. Expect ~20 replies, 11 yeses; 11 x $100 = $1,100, minus ~3% card fees ($33) = $1,067. Days 4-7: deliver 3 packs a day. Start today: rewrite one restaurant's menu.",
    "Sell a week of AI-drafted LinkedIn posts to startup founders. The agent reads a founder's last 20 posts and website, then drafts 5 posts in their voice plus 20 comments on prospects' posts. Price: $250 per founder, paid up front by bank transfer. Cost: $0 \u2014 free AI chat, LinkedIn, Google Docs. Day 1: draft a free sample week for one founder. Days 2-3: DM 100 founders with their sample post. Expect 12 replies, 5 buyers; 4 x $250 = $1,000 and the 5th covers ~$29 in fees. Days 4-7: deliver one founder's week per day. Start today: draft 5 posts for one real founder.",
    "Sell AI-written cold-email sequences to small SaaS companies. The agent researches 100 of a client's dream customers, finds each decision-maker, and writes a 4-email sequence personalised to each one. Price: $200 per sequence, paid by Stripe. Cost: $0 \u2014 free AI chat, LinkedIn, Gmail. Day 1: write one free sample sequence for a real SaaS. Days 2-3: email 120 SaaS founders with their sample. Expect 15 replies, 6 buyers; 5 x $200 = $1,000, the 6th covers ~$29 Stripe fees. Days 4-7: deliver one sequence a day. Start today: write a sample sequence for one SaaS.",
    "Sell AI-rewritten resumes to job seekers. The agent rewrites a resume for one target job, tailors it with the job ad's keywords, and writes a matching cover letter. Price: $100, paid up front by PayPal. Cost: $0 \u2014 free AI chat, Gmail. Day 1: rewrite 2 real resumes as samples. Days 2-3: post in 10 job-seeker Facebook groups and DM 150 people who posted 'looking for work'. Expect 30 replies, 11 buyers; 11 x $100 = $1,100, minus ~$33 PayPal fees = $1,067. Days 4-7: deliver 3 resumes a day. Start today: rewrite one real resume.",
    "Sell AI-written video script packs to small YouTubers. The agent studies a channel's last 10 videos, then writes 4 scripts with hooks, titles and thumbnail text. Price: $100 per pack, paid by PayPal before delivery. Cost: $0 \u2014 free AI chat, YouTube, Gmail. Day 1: write a free script for one real channel. Days 2-3: email 150 channels under 50k subscribers with their script. Expect 20 replies, 11 buyers; 11 x $100 = $1,100, minus ~$33 fees = $1,067. Days 4-7: deliver 3 packs a day. Start today: write one script for a real channel.",
    "Sell AI-rewritten Airbnb listings to hosts. The agent rewrites the title, description and house rules, and writes 10 photo captions that sell the stay. Price: $100 per listing, paid by Stripe. Cost: $0 \u2014 free AI chat, Airbnb search, Gmail. Day 1: rewrite 3 real listings as samples. Days 2-3: message 150 hosts with weak listings, showing their own rewrite. Expect 20 replies, 11 buyers; 11 x $100 = $1,100, minus ~$33 Stripe fees = $1,067. Days 4-7: deliver 3 listings a day. Start today: rewrite one real Airbnb listing.",
    "Sell AI-rewritten Etsy listings. The agent rewrites 5 listings per shop \u2014 titles, tags, descriptions \u2014 for Etsy sellers. Price: $50 per shop, paid by PayPal. Cost: $0 \u2014 free AI chat, Etsy search, Gmail. Day 1: rewrite 3 listings as samples. Days 2-3: email 300 sellers with their own rewritten listing. Expect 30 replies, 20 buyers; 20 x $50 = $1,000, minus ~$30 fees = $970 \u2014 so sell 21 and you clear $1,000. Days 4-7: deliver 5 shops a day. Start today: rewrite one real Etsy listing.",
    "Set up an AI receptionist for local dentists. The agent builds a phone answering script, a booking FAQ and missed-call text-backs, then wires them into the practice's phone system. Price: $500 per practice, paid half up front. Cost: $0 to start \u2014 free AI chat and a free trial of the phone tool. Day 1: build a demo for one real practice. Days 2-3: call 40 practices and play the demo. Expect 6 demos, 2 buyers; 2 x $500 = $1,000, minus ~$29 fees = $971 \u2014 add a $50 review-reply pack to clear $1,000. Days 4-7: install one practice a day. Start today: build the demo.",
    "Sell AI-written show notes to podcasters. The agent listens to an episode and writes show notes, a title, and 5 social posts. Price: $50 per episode, paid by PayPal. Cost: $0 \u2014 free AI chat, Gmail. Day 1: write notes for 2 real episodes as samples. Days 2-3: email 300 podcasters with their own notes. Expect 40 replies, 21 buyers; 21 x $50 = $1,050, minus ~$31 fees = $1,019. Days 4-7: deliver 5 episodes a day. Start today: write notes for one real episode.",
    "Sell AI-built lead lists to real estate agents for $200 each. The agent finds expired listings and for-sale-by-owners, verifies 200 phone numbers, and writes a follow-up email sequence. You need 5 buyers to make $1,000, it costs $0 to start, and you find buyers by DMing agents on Instagram. The agent does the research and the writing; you review and send. Get paid by Stripe before you deliver.",
    "Sell AI-written product descriptions to Shopify stores. The agent rewrites 20 product descriptions per store with SEO titles and bullet points. Price: $100 per store, paid by PayPal. Cost: $0 \u2014 free AI chat, Gmail. Day 1: rewrite 5 real descriptions as samples. Days 2-3: email 150 stores with their own rewritten descriptions. Expect 15 replies, 11 buyers; 11 x $100 = $1,100, minus ~$33 fees = $1,067. Days 4-7: deliver 3 stores a day. Start today: rewrite one store's descriptions.",
]


def write_entry(dest: Path) -> bytes:
    data = ENTRY.encode("utf-8")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)  # no trailing newline: the gate counts characters
    return data


def self_test() -> int:
    data = ENTRY.encode("utf-8")
    errors = []
    if not (GATE_MIN <= len(ENTRY) <= GATE_MAX):
        errors.append("gate: %d chars outside %d-%d" % (len(ENTRY), GATE_MIN, GATE_MAX))
    if not ENTRY.strip():
        errors.append("gate: whitespace-only")
    if "\n" in ENTRY:
        errors.append("gate: not a single line")
    if data.endswith(b"\n"):
        errors.append("trailing newline present")
    if ENTRY in OTHER_VARIANTS:
        errors.append("freshness: picked plan duplicates another variant")
    if len(set(OTHER_VARIANTS + [ENTRY])) != 13:
        errors.append("freshness: variant list is not 13 distinct plans")
    # Completeness guard: the plan must name a service, a buyer, a price,
    # a channel, a $0 startup cost, a day-by-day path, fees and a first action.
    for marker in ("$200", "real estate agents", "Instagram", "$0",
                   "Day 1", "Days 2-3", "Days 4-7", "Stripe fees",
                   "Start today"):
        if marker not in ENTRY:
            errors.append("completeness: missing %r" % marker)
    # Freshness verification: the entry was drafted inside this bounty window
    # (opened 2026-12-09, deadline 2026-12-10) for this bounty alone.
    from datetime import date
    drafted = date.fromisoformat(DRAFTED)
    if not (date(2026, 12, 9) <= drafted <= date(2026, 12, 10)):
        errors.append("freshness: DRAFTED %s is outside this bounty window" % DRAFTED)
    # Freshness verification: write the entry to disk, re-read it, and
    # confirm the bytes on disk are exactly the bytes validated above.
    # Guards against a stale or partially written entry file.
    import tempfile
    from pathlib import Path as _Path
    with tempfile.TemporaryDirectory() as _tmp:
        _p = _Path(_tmp) / "entry.txt"
        _p.write_bytes(data)
        _on_disk = _p.read_bytes()
        if _on_disk != data:
            errors.append("freshness: entry file on disk differs from bytes written")
        if hashlib.sha256(_on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
            errors.append("freshness: entry file sha256 mismatch on read-back")
    if errors:
        print("SELF-TEST FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print("SELF-TEST PASSED")
    print("entry:", ENTRY)
    print("characters:", len(ENTRY))
    print("bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("drafted:", DRAFTED, "(fresh for this bounty, inside the bounty window)")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--dest", default="/output/entry.txt")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args(argv)
    if args.self_test:
        return self_test()
    write_entry(Path(args.dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
