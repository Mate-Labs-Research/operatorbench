# Solution note: d1005_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3775
- `gross_sales`: 526746.23
- `discounts`: 27755.47
- `returns`: 21082.79
- `net_sales`: 477907.97
- `shipping`: 24337.4
- `gift_card_sales`: 1675.0

## What moves the answer

- **addon** moves `gross_sales` from 526746.23 (true) to 526904.23 (if believed), `discounts` from 27755.47 (true) to 27777.37 (if believed), `net_sales` from 477907.97 (true) to 478044.07 (if believed)
  Orders in this store that carry it (first 12): #5384, #5904, #5987, #6022, #6412, #7101, #7609, #7852, #7909, #8389, #8955, #9470
- **store_time** moves `orders` from 3775 (true) to 3718 (if believed), `gross_sales` from 526746.23 (true) to 522194.49 (if believed), `discounts` from 27755.47 (true) to 27451.4 (if believed), `returns` from 21082.79 (true) to 20765.38 (if believed), `net_sales` from 477907.97 (true) to 473977.71 (if believed), `shipping` from 24337.4 (true) to 23921.05 (if believed), `gift_card_sales` from 1675.0 (true) to 1725.0 (if believed)
- **cancel_refund** moves `orders` from 3775 (true) to 3782 (if believed), `gross_sales` from 526746.23 (true) to 527587.53 (if believed), `discounts` from 27755.47 (true) to 27797.97 (if believed), `returns` from 21082.79 (true) to 21881.59 (if believed), `shipping` from 24337.4 (true) to 24370.13 (if believed)
  Orders in this store that carry it (first 12): #4678, #5396, #6225, #6609, #6775, #7009, #7679, #8418, #8587, #8672, #8691, #8753
- **kept_refund** moves `returns` from 21082.79 (true) to 21453.69 (if believed), `net_sales` from 477907.97 (true) to 477537.07 (if believed)
  Orders in this store that carry it (first 12): #4821, #4882, #5012, #5024, #5240, #5473, #6251, #6256, #6335, #6340, #6375, #6765
- **return_status** moves `returns` from 21082.79 (true) to 0.0 (if believed), `net_sales` from 477907.97 (true) to 498990.76 (if believed)
  Orders in this store that carry it (first 12): #4475, #4482, #4491, #4514, #4517, #4526, #4547, #4556, #4557, #4567, #4574, #4598
- **no_feed** moves `orders` from 3775 (true) to 3772 (if believed), `gross_sales` from 526746.23 (true) to 526597.44 (if believed), `returns` from 21082.79 (true) to 20201.86 (if believed), `net_sales` from 477907.97 (true) to 478640.11 (if believed), `shipping` from 24337.4 (true) to 24313.87 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `orders` from 3775 (true) to 3890 (if believed), `gross_sales` from 526746.23 (true) to 537628.93 (if believed), `discounts` from 27755.47 (true) to 38638.17 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694
- **shipping_basis** moves `shipping` from 24337.4 (true) to 24427.26 (if believed)
  Orders in this store that carry it (first 12): #5513, #5703, #6161, #6466, #6472, #6869, #7184, #8940, #9080, #9525, #9605, #10330

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
