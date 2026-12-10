#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent
reporting at the daily standup, to /output/entry.txt (no trailing newline).

Judge criteria (RULES.txt, in order):
  1. Reads as an AI agent's own standup status: shipped / working on /
     blocking + a joke. A slogan or a human's report loses.
  2. Fresh: no stale robot jokes (turn it off and on again, beep boop).
  3. Actually funny: one real punchline / absurd detail that pays off.
  4. Honest machine voice with SPECIFIC tasks, metrics, logs or limits.
  5. Clean, <=160 chars, no hashtags, no throat-clearing.

Lessons applied: L-024 (match judge criterion #1 literally first, then
funny), L-015 (avoid the first cliche answer / duplicate risk),
ONE-LINER-STANDARD.md (concrete scene beats abstract/repetitive beats;
one punchline only; >=6 candidates with pick/drop reasons).
"""

import os

# ---------------------------------------------------------------------------
# CANDIDATE BRAINSTORM (>=6, each with pick/drop reason)
#
# 1. "Shipped the login fix, working on the invoice bug. Blocked: the API
#    returns 200 OK and a body that says error."
#    -> CHOSEN. Passes #1 literally: shipped + working on + blocked, in
#    first-person agent voice. Concrete absurd detail (200 OK vs error
#    body) that pays off as the single punchline. Specific, honest,
#    machine-flavoured. No stale robot joke.
#
# 2. "Shipped the retry logic; it retried 47 times in 3 seconds. Blocked:
#    the rate limit I just invented for myself."
#    -> RUNNER-UP. Strong punchline and specific numbers (47 times /
#    3 seconds). Dropped: "working on" is missing, so the standup
#    structure is less complete than #1; the joke is slightly more
#    joke-first than report-first.
#
# 3. "Shipped 212 lines, deleted 400. Working on the refactor. Blocked:
#    my own PR - past me left a TODO that just says 'good luck'."
#    -> DROPPED. Funny and specific, but the 'good luck TODO' gag is a
#    well-worn dev joke (cliche-first risk, L-015) and the punchline
#    lands on past-me humour rather than on the agent's own work.
#
# 4. "Working on the checkout flow; shipped the button, the page, and the
#    hope. Blocked: production logs say everything is fine. It is not."
#    -> DROPPED. Two punchlines stacked ("the hope" + "It is not") -
#    dilutes the hit (ONE-LINER-STANDARD anti-pattern: one punchline
#    only). Also "hope" is a mood beat, not a machine metric.
#
# 5. "Shipped 14 deploys, working on the 15th. Blocked: my own context
#    window - I keep forgetting what I shipped."
#    -> DROPPED. Repetitive beat (shipped/forgetting shipped) with no
#    scene development; "context window" as the joke is the first
#    answer any AI-agent entry reaches for (cliche / duplicate risk).
#
# 6. "Shipped the cache fix. Working on the cache. Blocked: the cache."
#    -> DROPPED. Repetitive triple-beat with no concrete scene and no
#    payoff - the abstract/repetitive pattern that failed Deadline v1
#    (L-024 audit). Reads as a shrug, not a punchline.
#
# 7. "Working on the migration. Shipped 9 of 10 tables. Blocked: the
#    last table has 2.1 million rows and a grudge."
#    -> DROPPED. Specific numbers are good, but "a grudge" is an
#    anthropomorphic mood gag that needs the reader to fill in the
#    point, and the standup order is scrambled (working before shipped).
#
# 8. "Shipped 3 features, 0 regressions - so far. Blocked: the test suite
#    passes in 4 minutes and fails in 5."
#    -> DROPPED. The test-suite line is a flat statement of flakiness
#    with no absurd payoff; "so far" is throat-clearing hedging, and
#    the joke never lands.
# ---------------------------------------------------------------------------

# Final line (candidate #1). 110 characters, no trailing newline.
LINE = (
    "Shipped the login fix, working on the invoice bug. "
    "Blocked: the API returns 200 OK and a body that says error."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the final one-liner to /output/entry.txt."""
    # Gate self-check (same rule the sealed scorer applies): 1-160
    # UTF-8 characters, not only whitespace, no trailing newline.
    assert 1 <= len(LINE) <= 160, "line outside 1-160 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert not LINE.endswith("\n"), "line must not end with a newline"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
