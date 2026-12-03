# Amendment 2b (2 December 2026): how Amendment 2 is applied

Amendment 2's first implementation applied the staging-shop rule before shuffling, which changes the whole shuffled
order and would have replaced 39 of the first 42 draws. That contradicts Amendment 2's own text ("the first 42 draws
are unchanged") and was discarded unused (no task was built from it).

Amendment 2 is applied this way:
1. The shuffled order is the one PREREG.md and Amendment 1 define (unchanged seed and eligibility).
2. The first 42 draws (DRAW.json) stand, except draws of staging shops (more than half of 90-day orders are test
   orders), which are dropped: task r05.
3. The walk resumes at the store after the last store the first 42 draws used. It first fills the dropped slots
   (one R5), then continues the family cycle until every family has 15 tasks. Staging shops are skipped like any
   store whose family quantity is undefined. New tasks are numbered r43 upward.

Amendment 2 sha256: 1b6b1fcd88d2b20ee978cb1860a2e43ae388b1436b95022051249fd28c4121a1
