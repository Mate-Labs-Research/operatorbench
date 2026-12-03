# Solution note: d1004_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 4939
- `gross_sales`: 179229.73
- `discounts`: 29558.78
- `returns`: 680.94
- `net_sales`: 148990.01
- `shipping`: 49327.86
- `gift_card_sales`: 1500.0

## What moves the answer

- **failed_refund** moves `returns` from 680.94 (true) to 687.24 (if believed), `net_sales` from 148990.01 (true) to 148983.71 (if believed)
- **addon** moves `gross_sales` from 179229.73 (true) to 179264.73 (if believed), `discounts` from 29558.78 (true) to 29565.78 (if believed), `net_sales` from 148990.01 (true) to 149018.01 (if believed)
  Orders in this store that carry it (first 3): #6341, #9746, #28882
- **store_time** moves `orders` from 4939 (true) to 4965 (if believed), `gross_sales` from 179229.73 (true) to 180230.29 (if believed), `discounts` from 29558.78 (true) to 29599.37 (if believed), `net_sales` from 148990.01 (true) to 149949.98 (if believed), `shipping` from 49327.86 (true) to 49604.5 (if believed), `gift_card_sales` from 1500.0 (true) to 1550.0 (if believed)
- **cancel_refund** moves `orders` from 4939 (true) to 4960 (if believed), `gross_sales` from 179229.73 (true) to 179977.08 (if believed), `discounts` from 29558.78 (true) to 29712.22 (if believed), `returns` from 680.94 (true) to 1274.85 (if believed), `shipping` from 49327.86 (true) to 49496.18 (if believed)
  Orders in this store that carry it (first 12): #4949, #4959, #4987, #5009, #5634, #6240, #6369, #6414, #6725, #7438, #7671, #7753
- **return_status** moves `returns` from 680.94 (true) to 0.0 (if believed), `net_sales` from 148990.01 (true) to 149670.95 (if believed)
  Orders in this store that carry it (first 12): #4414, #4569, #4792, #4793, #4810, #4909, #4925, #5051, #5117, #5154, #5219, #5229
- **no_feed** moves `orders` from 4939 (true) to 4935 (if believed), `gross_sales` from 179229.73 (true) to 179160.13 (if believed), `discounts` from 29558.78 (true) to 29554.43 (if believed), `returns` from 680.94 (true) to 583.14 (if believed), `net_sales` from 148990.01 (true) to 149022.56 (if believed), `shipping` from 49327.86 (true) to 49305.06 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `orders` from 4939 (true) to 4989 (if believed), `gross_sales` from 179229.73 (true) to 181539.96 (if believed), `discounts` from 29558.78 (true) to 31869.01 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084
- **shipping_basis** moves `shipping` from 49327.86 (true) to 49520.81 (if believed)
  Orders in this store that carry it (first 12): #5042, #5074, #5520, #5543, #6087, #6461, #6735, #7231, #7350, #7387, #7468, #8612

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
