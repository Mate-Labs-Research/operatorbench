# Solution note: d1009_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2044
- `gross_sales`: 153795.33
- `discounts`: 14364.72
- `returns`: 753.9
- `net_sales`: 138676.71
- `shipping`: 6500.14
- `gift_card_sales`: 1775.0

## What moves the answer

- **addon** moves `gross_sales` from 153795.33 (true) to 153980.33 (if believed), `discounts` from 14364.72 (true) to 14394.02 (if believed), `net_sales` from 138676.71 (true) to 138832.41 (if believed)
  Orders in this store that carry it (first 12): CG9295-D2C, CG9951-D2C, CG10661-D2C, CG10738-D2C, CG10922-D2C, CG11066-D2C, CG11819-D2C, CG13220-D2C, CG15183-D2C, CG16136-D2C, CG16153-D2C, CG16469-D2C
- **store_time** moves `orders` from 2044 (true) to 2042 (if believed), `gross_sales` from 153795.33 (true) to 153528.11 (if believed), `discounts` from 14364.72 (true) to 14337.32 (if believed), `net_sales` from 138676.71 (true) to 138436.89 (if believed), `shipping` from 6500.14 (true) to 6439.59 (if believed)
- **kept_refund** moves `returns` from 753.9 (true) to 784.6 (if believed), `net_sales` from 138676.71 (true) to 138646.01 (if believed)
  Orders in this store that carry it (first 11): CG9651-D2C, CG9674-D2C, CG13917-D2C, CG15674-D2C, CG16545-D2C, CG18622-D2C, CG20137-D2C, CG20591-D2C, CG20836-D2C, CG22277-D2C, CG22850-D2C
- **return_status** moves `returns` from 753.9 (true) to 784.6 (if believed), `net_sales` from 138676.71 (true) to 138646.01 (if believed)
  Orders in this store that carry it (first 12): CG8310-D2C, CG9651-D2C, CG9674-D2C, CG13917-D2C, CG15674-D2C, CG15872-D2C, CG16377-D2C, CG16545-D2C, CG18622-D2C, CG20137-D2C, CG20173-D2C, CG20591-D2C
- **paid_status** moves `orders` from 2044 (true) to 2078 (if believed), `gross_sales` from 153795.33 (true) to 158647.9 (if believed), `discounts` from 14364.72 (true) to 19217.29 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C
- **shipping_basis** moves `shipping` from 6500.14 (true) to 6562.84 (if believed)
  Orders in this store that carry it (first 12): CG9718-D2C, CG9781-D2C, CG11761-D2C, CG12294-D2C, CG13486-D2C, CG13918-D2C, CG14373-D2C, CG15699-D2C, CG17504-D2C, CG20660-D2C, CG21575-D2C, CG23790-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
