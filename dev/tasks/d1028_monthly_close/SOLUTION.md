# Solution note: d1028_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3488
- `gross_sales`: 470324.33
- `discounts`: 34369.02
- `returns`: 7861.36
- `net_sales`: 428093.95
- `shipping`: 9799.81
- `gift_card_sales`: 375.0

## What moves the answer

- **store_time** moves `orders` from 3488 (true) to 3496 (if believed), `gross_sales` from 470324.33 (true) to 472008.25 (if believed), `discounts` from 34369.02 (true) to 34817.22 (if believed), `returns` from 7861.36 (true) to 7772.26 (if believed), `net_sales` from 428093.95 (true) to 429418.77 (if believed), `shipping` from 9799.81 (true) to 9833.7 (if believed), `gift_card_sales` from 375.0 (true) to 400.0 (if believed)
- **cancel_refund** moves `orders` from 3488 (true) to 3496 (if believed), `gross_sales` from 470324.33 (true) to 471429.39 (if believed), `discounts` from 34369.02 (true) to 34467.48 (if believed), `returns` from 7861.36 (true) to 8867.96 (if believed), `shipping` from 9799.81 (true) to 9829.71 (if believed)
  Orders in this store that carry it (first 12): #PW3581, #PW3786, #PW4514, #PW4988, #PW5121, #PW5157, #PW6527, #PW6640, #PW7408, #PW7587, #PW8023, #PW8774
- **kept_refund** moves `returns` from 7861.36 (true) to 8332.76 (if believed), `net_sales` from 428093.95 (true) to 427622.55 (if believed)
  Orders in this store that carry it (first 12): #PW4533, #PW4861, #PW6069, #PW7611, #PW7837, #PW8101, #PW9545, #PW10417, #PW11473, #PW11774, #PW11811, #PW12373
- **return_status** moves `returns` from 7861.36 (true) to 0.0 (if believed), `net_sales` from 428093.95 (true) to 435955.31 (if believed)
  Orders in this store that carry it (first 12): #PW3322, #PW3414, #PW3440, #PW3486, #PW3522, #PW3524, #PW3623, #PW3633, #PW3659, #PW3697, #PW3699, #PW3722
- **no_feed** moves `orders` from 3488 (true) to 3487 (if believed), `gross_sales` from 470324.33 (true) to 470288.33 (if believed), `returns` from 7861.36 (true) to 7748.86 (if believed), `net_sales` from 428093.95 (true) to 428170.45 (if believed), `shipping` from 9799.81 (true) to 9784.86 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596
- **paid_status** moves `orders` from 3488 (true) to 3490 (if believed), `gross_sales` from 470324.33 (true) to 470430.33 (if believed), `discounts` from 34369.02 (true) to 34475.02 (if believed)
  Orders in this store that carry it (first 12): #PW3331, #PW3549, #PW4151, #PW4229, #PW5802, #PW6001, #PW6366, #PW7482, #PW7522, #PW8872, #PW9445, #PW9864
- **shipping_basis** moves `shipping` from 9799.81 (true) to 9818.74 (if believed)
  Orders in this store that carry it (first 12): #PW3327, #PW3450, #PW3638, #PW3802, #PW4220, #PW4576, #PW4588, #PW5001, #PW5059, #PW5100, #PW5128, #PW5168

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
