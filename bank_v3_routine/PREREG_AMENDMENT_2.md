# Amendment 2 to PREREG.md (2 December 2026)

Made after 6 of 42 tasks were built and before any model was run on this split. No model output on this split
existed when it was written.

1. Scale. The split grows from 6 to 15 tasks per family (105 tasks). The draw continues the same seeded walk
   (draw.py with PER_FAMILY = 15); the first 42 draws are unchanged.
2. Trading stores only. A store is not eligible if more than half of its orders in the 90-day profile are test orders
   (test_orders / orders_90d > 0.5), which identifies staging shops. One drawn store (task r05) was such a shop; it is
   dropped and its family gets the next store in the walk.

PREREG.md sha256: 19f46493ef7857075b85ebd8860cb6705a745a3814d723834a5d518905d085e9
Amendment 1 sha256: 03064617f14842d386df74028e4848330e95a090a3ed8f945a7ce621cc4c5f5a
