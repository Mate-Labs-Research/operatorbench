# Solution note: d1016_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `newbie10_new_customers`: 1100
- `newbie10_avg_basket`: 303.9
- `newbie10_discount_total`: 64732.08
- `newbie10_repeat_60d_pct`: 19.27
- `hello20_new_customers`: 1014
- `hello20_avg_basket`: 309.0
- `hello20_discount_total`: 46614.96
- `hello20_repeat_60d_pct`: 17.06

## What moves the answer

- **addon** moves `newbie10_avg_basket` from 303.9 (true) to 304.2 (if believed), `newbie10_discount_total` from 64732.08 (true) to 64815.28 (if believed), `hello20_avg_basket` from 309.0 (true) to 309.22 (if believed)
  Orders in this store that carry it (first 6): #4578, #4638, #5528, #11212, #11708, #18082
- **store_time** moves `newbie10_new_customers` from 1100 (true) to 1094 (if believed), `newbie10_avg_basket` from 303.9 (true) to 303.35 (if believed), `newbie10_discount_total` from 64732.08 (true) to 64431.51 (if believed), `newbie10_repeat_60d_pct` from 19.27 (true) to 19.2 (if believed), `hello20_new_customers` from 1014 (true) to 1009 (if believed), `hello20_avg_basket` from 309.0 (true) to 311.23 (if believed), `hello20_discount_total` from 46614.96 (true) to 46545.56 (if believed), `hello20_repeat_60d_pct` from 17.06 (true) to 16.95 (if believed)
- **cancel_refund** moves `newbie10_new_customers` from 1100 (true) to 1101 (if believed), `newbie10_avg_basket` from 303.9 (true) to 303.82 (if believed), `newbie10_discount_total` from 64732.08 (true) to 64756.66 (if believed), `newbie10_repeat_60d_pct` from 19.27 (true) to 19.26 (if believed), `hello20_new_customers` from 1014 (true) to 1016 (if believed), `hello20_avg_basket` from 309.0 (true) to 308.63 (if believed), `hello20_discount_total` from 46614.96 (true) to 46654.96 (if believed), `hello20_repeat_60d_pct` from 17.06 (true) to 17.03 (if believed)
  Orders in this store that carry it (first 12): #1958, #2647, #4367, #5397, #6367, #7529, #8035, #9193, #9405, #9952, #11361, #11566
- **no_feed** moves `newbie10_new_customers` from 1100 (true) to 1096 (if believed), `newbie10_avg_basket` from 303.9 (true) to 303.63 (if believed), `newbie10_discount_total` from 64732.08 (true) to 64412.66 (if believed), `newbie10_repeat_60d_pct` from 19.27 (true) to 18.98 (if believed), `hello20_new_customers` from 1014 (true) to 1011 (if believed), `hello20_avg_basket` from 309.0 (true) to 308.69 (if believed), `hello20_discount_total` from 46614.96 (true) to 46367.43 (if believed), `hello20_repeat_60d_pct` from 17.06 (true) to 16.82 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `newbie10_new_customers` from 1100 (true) to 1096 (if believed), `newbie10_avg_basket` from 303.9 (true) to 302.99 (if believed), `newbie10_discount_total` from 64732.08 (true) to 64486.14 (if believed), `newbie10_repeat_60d_pct` from 19.27 (true) to 20.62 (if believed), `hello20_new_customers` from 1014 (true) to 1013 (if believed), `hello20_avg_basket` from 309.0 (true) to 308.91 (if believed), `hello20_discount_total` from 46614.96 (true) to 46594.96 (if believed), `hello20_repeat_60d_pct` from 17.06 (true) to 19.25 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
