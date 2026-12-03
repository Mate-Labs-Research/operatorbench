# Solution note: d1017_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3576
- `gross_sales`: 2860498.22
- `discounts`: 447781.69
- `returns`: 53767.06
- `net_sales`: 2358949.47
- `shipping`: 13377.5
- `gift_card_sales`: 1050.0

## What moves the answer

- **failed_refund** moves `returns` from 53767.06 (true) to 55247.79 (if believed), `net_sales` from 2358949.47 (true) to 2357468.74 (if believed)
  Orders in this store that carry it (first 12): AC-3875, AC-4091, AC-5819, AC-7225, AC-10038, AC-11239, AC-12785, AC-15706, AC-15714, AC-16216, AC-17839, AC-19553
- **store_time** moves `orders` from 3576 (true) to 3577 (if believed), `gross_sales` from 2860498.22 (true) to 2866740.88 (if believed), `discounts` from 447781.69 (true) to 457157.16 (if believed), `returns` from 53767.06 (true) to 54100.6 (if believed), `net_sales` from 2358949.47 (true) to 2355483.12 (if believed), `shipping` from 13377.5 (true) to 13443.27 (if believed)
- **kept_refund** moves `returns` from 53767.06 (true) to 56241.44 (if believed), `net_sales` from 2358949.47 (true) to 2356475.09 (if believed)
  Orders in this store that carry it (first 12): AC-3971, AC-4091, AC-4338, AC-5029, AC-5538, AC-5615, AC-5799, AC-5984, AC-6567, AC-6666, AC-7564, AC-7868
- **return_status** moves `returns` from 53767.06 (true) to 56241.44 (if believed), `net_sales` from 2358949.47 (true) to 2356475.09 (if believed)
  Orders in this store that carry it (first 12): AC-3971, AC-4091, AC-4338, AC-5029, AC-5538, AC-5615, AC-5799, AC-5984, AC-6567, AC-6666, AC-7564, AC-7868
- **no_feed** moves `orders` from 3576 (true) to 3502 (if believed), `gross_sales` from 2860498.22 (true) to 2821003.11 (if believed), `discounts` from 447781.69 (true) to 441808.15 (if believed), `returns` from 53767.06 (true) to 32686.72 (if believed), `net_sales` from 2358949.47 (true) to 2346508.24 (if believed), `shipping` from 13377.5 (true) to 13182.42 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `orders` from 3576 (true) to 3664 (if believed), `gross_sales` from 2860498.22 (true) to 2899561.39 (if believed), `discounts` from 447781.69 (true) to 486844.86 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
