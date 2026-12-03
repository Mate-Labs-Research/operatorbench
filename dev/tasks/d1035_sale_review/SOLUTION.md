# Solution note: d1035_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_necklaces`: 730
- `units_earrings`: 752
- `units_rings`: 792
- `sales_necklaces`: 304162.11
- `sales_earrings`: 287874.08
- `sales_rings`: 284240.03

## What moves the answer

- **store_time** moves `units_necklaces` from 730 (true) to 737 (if believed), `units_rings` from 792 (true) to 771 (if believed), `units_earrings` from 752 (true) to 722 (if believed), `sales_necklaces` from 304162.11 (true) to 309488.2 (if believed), `sales_rings` from 284240.03 (true) to 279172.65 (if believed), `sales_earrings` from 287874.08 (true) to 277198.55 (if believed)
- **no_feed** moves `units_necklaces` from 730 (true) to 705 (if believed), `units_earrings` from 752 (true) to 735 (if believed), `units_rings` from 792 (true) to 778 (if believed), `sales_necklaces` from 304162.11 (true) to 292669.47 (if believed), `sales_earrings` from 287874.08 (true) to 281284.76 (if believed), `sales_rings` from 284240.03 (true) to 278237.87 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `units_necklaces` from 730 (true) to 739 (if believed), `units_earrings` from 752 (true) to 755 (if believed), `units_rings` from 792 (true) to 807 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
