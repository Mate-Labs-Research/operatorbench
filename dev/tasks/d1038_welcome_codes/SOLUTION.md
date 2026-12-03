# Solution note: d1038_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `newbie15_new_customers`: 843
- `newbie15_avg_basket`: 54.74
- `newbie15_discount_total`: 9540.32
- `newbie15_repeat_60d_pct`: 68.09
- `hi15_new_customers`: 386
- `hi15_avg_basket`: 99.4
- `hi15_discount_total`: 7417.6
- `hi15_repeat_60d_pct`: 69.69

## What moves the answer

- **addon** moves `newbie15_avg_basket` from 54.74 (true) to 54.76 (if believed), `newbie15_discount_total` from 9540.32 (true) to 9544.11 (if believed), `hi15_avg_basket` from 99.4 (true) to 99.47 (if believed), `hi15_discount_total` from 7417.6 (true) to 7424.2 (if believed)
  Orders in this store that carry it (first 5): #9134-US, #19667-US, #25813-US, #28880-US, #32695-US
- **store_time** moves `newbie15_new_customers` from 843 (true) to 835 (if believed), `newbie15_avg_basket` from 54.74 (true) to 54.54 (if believed), `newbie15_discount_total` from 9540.32 (true) to 9418.25 (if believed), `newbie15_repeat_60d_pct` from 68.09 (true) to 68.02 (if believed), `hi15_new_customers` from 386 (true) to 387 (if believed), `hi15_avg_basket` from 99.4 (true) to 99.08 (if believed), `hi15_discount_total` from 7417.6 (true) to 7432.6 (if believed), `hi15_repeat_60d_pct` from 69.69 (true) to 69.77 (if believed)
- **cancel_refund** moves `hi15_new_customers` from 386 (true) to 387 (if believed), `hi15_avg_basket` from 99.4 (true) to 99.36 (if believed), `hi15_discount_total` from 7417.6 (true) to 7448.59 (if believed), `hi15_repeat_60d_pct` from 69.69 (true) to 69.77 (if believed)
  Orders in this store that carry it (first 12): #9354-US, #9974-US, #10253-US, #10429-US, #12481-US, #12752-US, #12875-US, #13793-US, #14421-US, #14844-US, #15002-US, #15236-US
- **no_feed** moves `newbie15_new_customers` from 843 (true) to 808 (if believed), `newbie15_avg_basket` from 54.74 (true) to 55.6 (if believed), `newbie15_discount_total` from 9540.32 (true) to 9317.8 (if believed), `newbie15_repeat_60d_pct` from 68.09 (true) to 67.08 (if believed), `hi15_new_customers` from 386 (true) to 377 (if believed), `hi15_avg_basket` from 99.4 (true) to 100.34 (if believed), `hi15_discount_total` from 7417.6 (true) to 7241.77 (if believed), `hi15_repeat_60d_pct` from 69.69 (true) to 69.23 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `newbie15_repeat_60d_pct` from 68.09 (true) to 70.82 (if believed), `hi15_repeat_60d_pct` from 69.69 (true) to 72.02 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
