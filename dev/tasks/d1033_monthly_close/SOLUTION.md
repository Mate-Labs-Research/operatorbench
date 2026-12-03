# Solution note: d1033_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2537
- `gross_sales`: 312730.72
- `discounts`: 28337.47
- `returns`: 7962.65
- `net_sales`: 276430.6
- `shipping`: 17212.95
- `gift_card_sales`: 300.0

## What moves the answer

- **store_time** moves `orders` from 2537 (true) to 2528 (if believed), `gross_sales` from 312730.72 (true) to 311230.9 (if believed), `discounts` from 28337.47 (true) to 28237.31 (if believed), `returns` from 7962.65 (true) to 7863.91 (if believed), `net_sales` from 276430.6 (true) to 275129.68 (if believed), `shipping` from 17212.95 (true) to 17004.4 (if believed)
- **kept_refund** moves `returns` from 7962.65 (true) to 8395.79 (if believed), `net_sales` from 276430.6 (true) to 275997.46 (if believed)
  Orders in this store that carry it (first 12): #SC5029, #SC5365, #SC6214, #SC6270, #SC6316, #SC6360, #SC6983, #SC7195, #SC7238, #SC7650, #SC8090, #SC8183
- **return_status** moves `returns` from 7962.65 (true) to 7807.47 (if believed), `net_sales` from 276430.6 (true) to 276585.78 (if believed)
  Orders in this store that carry it (first 12): #SC5029, #SC5077, #SC5140, #SC5365, #SC6084, #SC6103, #SC6176, #SC6214, #SC6270, #SC6316, #SC6839, #SC6983
- **no_feed** moves `orders` from 2537 (true) to 2536 (if believed), `gross_sales` from 312730.72 (true) to 312649.72 (if believed), `returns` from 7962.65 (true) to 7791.06 (if believed), `net_sales` from 276430.6 (true) to 276521.19 (if believed), `shipping` from 17212.95 (true) to 17193.0 (if believed)
  Orders in this store that carry it (first 12): #SC4971, #SC5192, #SC5226, #SC5279, #SC5320, #SC5521, #SC5628, #SC5644, #SC5664, #SC5742, #SC5799, #SC5846
- **paid_status** moves `orders` from 2537 (true) to 2565 (if believed), `gross_sales` from 312730.72 (true) to 315103.65 (if believed), `discounts` from 28337.47 (true) to 30710.4 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878
- **shipping_basis** moves `shipping` from 17212.95 (true) to 17297.7 (if believed)
  Orders in this store that carry it (first 12): #SC5108, #SC5894, #SC5999, #SC6283, #SC6385, #SC8025, #SC8094, #SC8399, #SC8694, #SC8906, #SC8917, #SC9229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
