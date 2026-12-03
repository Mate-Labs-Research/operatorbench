# Solution note: d1031_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_boots`: 639
- `units_sneakers`: 307
- `units_sandals`: 349
- `units_care`: 307
- `units_no_product_type`: 24
- `sales_boots`: 111831.07
- `sales_sneakers`: 34198.59
- `sales_sandals`: 23007.24
- `sales_care`: 5231.69
- `sales_no_product_type`: 1272.4

## What moves the answer

- **store_time** moves `units_boots` from 639 (true) to 606 (if believed), `units_sneakers` from 307 (true) to 304 (if believed), `units_sandals` from 349 (true) to 338 (if believed), `units_care` from 307 (true) to 289 (if believed), `units_no_product_type` from 24 (true) to 23 (if believed), `sales_boots` from 111831.07 (true) to 106597.19 (if believed), `sales_sneakers` from 34198.59 (true) to 34375.46 (if believed), `sales_sandals` from 23007.24 (true) to 22156.38 (if believed), `sales_care` from 5231.69 (true) to 4987.68 (if believed), `sales_no_product_type` from 1272.4 (true) to 1149.0 (if believed)
- **cancel_refund** moves `units_boots` from 639 (true) to 640 (if believed), `units_sneakers` from 307 (true) to 308 (if believed), `sales_boots` from 111831.07 (true) to 112039.07 (if believed), `sales_sneakers` from 34198.59 (true) to 34323.39 (if believed)
  Orders in this store that carry it (first 12): #8993, #10011, #10546, #11502, #12888, #13112, #13677, #14908, #15572, #16193, #16738, #19243
- **no_feed** moves `units_boots` from 639 (true) to 635 (if believed), `units_sneakers` from 307 (true) to 303 (if believed), `units_sandals` from 349 (true) to 346 (if believed), `units_care` from 307 (true) to 301 (if believed), `sales_boots` from 111831.07 (true) to 111140.75 (if believed), `sales_sneakers` from 34198.59 (true) to 33742.18 (if believed), `sales_sandals` from 23007.24 (true) to 22800.04 (if believed), `sales_care` from 5231.69 (true) to 5149.29 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `units_boots` from 639 (true) to 652 (if believed), `units_sneakers` from 307 (true) to 317 (if believed), `units_sandals` from 349 (true) to 354 (if believed), `units_care` from 307 (true) to 316 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
