# Solution note: d1041_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3246
- `gross_sales`: 232097.74
- `discounts`: 28152.83
- `returns`: 3619.11
- `net_sales`: 200325.8
- `shipping`: 16769.52
- `gift_card_sales`: 325.0

## What moves the answer

- **addon** moves `gross_sales` from 232097.74 (true) to 232286.6 (if believed), `discounts` from 28152.83 (true) to 28180.23 (if believed), `net_sales` from 200325.8 (true) to 200487.26 (if believed)
  Orders in this store that carry it (first 12): STU4234, STU4436, STU4627, STU5079, STU5385, STU5681, STU5961, STU8421, STU8911, STU9214, STU9501, STU9771
- **store_time** moves `orders` from 3246 (true) to 3238 (if believed), `gross_sales` from 232097.74 (true) to 231348.97 (if believed), `discounts` from 28152.83 (true) to 27831.08 (if believed), `net_sales` from 200325.8 (true) to 199898.78 (if believed), `shipping` from 16769.52 (true) to 16711.83 (if believed)
- **kept_refund** moves `returns` from 3619.11 (true) to 3688.86 (if believed), `net_sales` from 200325.8 (true) to 200256.05 (if believed)
  Orders in this store that carry it (first 12): STU4109, STU4116, STU4567, STU4782, STU5102, STU5359, STU5908, STU6747, STU6957, STU8705, STU9467, STU10060
- **return_status** moves `returns` from 3619.11 (true) to 0.0 (if believed), `net_sales` from 200325.8 (true) to 203944.91 (if believed)
  Orders in this store that carry it (first 12): STU3781, STU3952, STU4038, STU4055, STU4136, STU4218, STU4224, STU4337, STU4459, STU4466, STU4485, STU4561
- **no_feed** moves `orders` from 3246 (true) to 3237 (if believed), `gross_sales` from 232097.74 (true) to 231507.8 (if believed), `discounts` from 28152.83 (true) to 28063.42 (if believed), `returns` from 3619.11 (true) to 3274.03 (if believed), `net_sales` from 200325.8 (true) to 200170.35 (if believed), `shipping` from 16769.52 (true) to 16708.98 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `orders` from 3246 (true) to 3266 (if believed), `gross_sales` from 232097.74 (true) to 234207.54 (if believed), `discounts` from 28152.83 (true) to 30262.63 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441
- **shipping_basis** moves `shipping` from 16769.52 (true) to 16824.47 (if believed)
  Orders in this store that carry it (first 9): STU4177, STU4349, STU7425, STU10844, STU10855, STU12703, STU13753, STU23943, STU32148

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
