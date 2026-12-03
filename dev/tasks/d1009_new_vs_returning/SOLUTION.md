# Solution note: d1009_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1682
- `returning_customers`: 525
- `new_customer_orders`: 1742
- `new_customer_product_sales`: 116092.35
- `returning_customer_product_sales`: 38416.32

## What moves the answer

- **store_time** moves `new_customers` from 1682 (true) to 1686 (if believed), `returning_customers` from 525 (true) to 524 (if believed), `new_customer_orders` from 1742 (true) to 1745 (if believed), `new_customer_product_sales` from 116092.35 (true) to 116831.09 (if believed), `returning_customer_product_sales` from 38416.32 (true) to 38467.77 (if believed)
- **cancel_refund** moves `new_customers` from 1682 (true) to 1681 (if believed), `returning_customers` from 525 (true) to 526 (if believed), `new_customer_orders` from 1742 (true) to 1741 (if believed), `new_customer_product_sales` from 116092.35 (true) to 116038.35 (if believed), `returning_customer_product_sales` from 38416.32 (true) to 38470.32 (if believed)
  Orders in this store that carry it (first 5): CG15769-D2C, CG20457-D2C, CG21127-D2C, CG22607-D2C, CG23272-D2C
- **kept_refund** moves `new_customer_product_sales` from 116092.35 (true) to 116054.35 (if believed)
  Orders in this store that carry it (first 11): CG9651-D2C, CG9674-D2C, CG13917-D2C, CG15674-D2C, CG16545-D2C, CG18622-D2C, CG20137-D2C, CG20591-D2C, CG20836-D2C, CG22277-D2C, CG22850-D2C
- **return_status** moves `new_customer_product_sales` from 116092.35 (true) to 116054.35 (if believed)
  Orders in this store that carry it (first 12): CG8310-D2C, CG9651-D2C, CG9674-D2C, CG13917-D2C, CG15674-D2C, CG15872-D2C, CG16377-D2C, CG16545-D2C, CG18622-D2C, CG20137-D2C, CG20173-D2C, CG20591-D2C
- **paid_status** moves `new_customers` from 1682 (true) to 1708 (if believed), `returning_customers` from 525 (true) to 537 (if believed), `new_customer_orders` from 1742 (true) to 1771 (if believed), `new_customer_product_sales` from 116092.35 (true) to 115956.35 (if believed), `returning_customer_product_sales` from 38416.32 (true) to 38552.32 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C
- **order_count** moves `new_customers` from 1682 (true) to 1654 (if believed), `returning_customers` from 525 (true) to 553 (if believed), `new_customer_orders` from 1742 (true) to 1713 (if believed), `new_customer_product_sales` from 116092.35 (true) to 113782.59 (if believed), `returning_customer_product_sales` from 38416.32 (true) to 40726.08 (if believed)
  Orders in this store that carry it (first 12): CG7896-D2C, CG7930-D2C, CG7931-D2C, CG7983-D2C, CG7989-D2C, CG8012-D2C, CG8057-D2C, CG8126-D2C, CG8145-D2C, CG8173-D2C, CG8243-D2C, CG8272-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
