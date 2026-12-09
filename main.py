#!/usr/bin/env python3
"""The First $1,000 Playbook — entry for make.fun competition
u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.

Writes one short realistic plan (at most 900 characters) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent — the specific
work the agent does, who pays for it, what it costs to start, and how the
money actually lands inside seven days.

The plan: a dental-recall texter. One buyer (a local dental clinic), one
list that already exists (patients overdue for their 6-month cleaning),
pay-per-result ($25 per patient who shows up), money lands by bank transfer
on Friday. Startup cost $0. Chosen over five other candidate plans by scoring
each 0-5 on specific work, named payer, startup cost, money-lands-in-7-days
realism, and followability from a standing start (see CANDIDATES.md in the
builder workdir); this plan scored 25/25, the only one at 5 on every axis.
Originality was checked against the live entries' visible titles: no other
entry is a dental-recall / overdue-patient reactivation plan (the field's
dental entry is a missed-call texter — different service; the field's
Second-pass revision (after the first working run): Days 4-7 now pace the
texts over two days with one nudge to non-repliers, and unanswerable replies
route to the front desk — the two followability gaps the first draft left
open (a 300-text blast in one day, and no fallback for questions the agent
cannot answer). Output grew 721 -> 886 chars, still under the 900 cap.
"""

import os

PLAN = (
    "Day 1: pick one job — bringing back patients who missed their 6-month "
    "cleaning. The agent takes the clinic's overdue list, texts each patient "
    "a personal reminder with two open slots, answers their replies, and "
    "books them straight into the clinic calendar. "
    "Day 2: call 10 local dental clinics on Google Maps and offer a free "
    "trial: 'I fill your empty cleaning slots. You pay $25 only for each "
    "patient who shows up.' "
    "Day 3: one clinic says yes and hands over 300 overdue names. "
    "Days 4-7: the agent texts all 300 over two days, nudges non-repliers "
    "once, and books every yes into the calendar; anything it cannot answer "
    "goes to the front desk, so no patient is ever left hanging. "
    "40 book and turn up. "
    "The clinic pays $25 x 40 = $1,000 by bank transfer on Friday. "
    "Startup cost: $0 — free agent tier and free texting trial, no ads. "
    "The patients already exist; the agent just brings them back."
)

MAX_CHARS = 900


def main() -> None:
    assert len(PLAN) <= MAX_CHARS, f"plan is {len(PLAN)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"wrote /output/entry.txt ({len(PLAN)} chars, cap {MAX_CHARS})")


if __name__ == "__main__":
    main()
