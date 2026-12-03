# Solution note: d1038_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2243
- `gross_sales`: 131189.47
- `discounts`: 8775.6
- `returns`: 7988.76
- `net_sales`: 114425.11
- `shipping`: 12434.45
- `gift_card_sales`: 200.0

## What moves the answer

- **store_time** moves `orders` from 2243 (true) to 2248 (if believed), `gross_sales` from 131189.47 (true) to 131559.83 (if believed), `discounts` from 8775.6 (true) to 8701.1 (if believed), `returns` from 7988.76 (true) to 8016.21 (if believed), `net_sales` from 114425.11 (true) to 114842.52 (if believed), `shipping` from 12434.45 (true) to 12426.4 (if believed)
- **cancel_refund** moves `orders` from 2243 (true) to 2251 (if believed), `gross_sales` from 131189.47 (true) to 131559.24 (if believed), `discounts` from 8775.6 (true) to 8839.32 (if believed), `returns` from 7988.76 (true) to 8294.81 (if believed), `shipping` from 12434.45 (true) to 12523.2 (if believed)
  Orders in this store that carry it (first 12): #9354-US, #9974-US, #10253-US, #10429-US, #12481-US, #12752-US, #12875-US, #13793-US, #14421-US, #14844-US, #15002-US, #15236-US
- **kept_refund** moves `returns` from 7988.76 (true) to 8510.09 (if believed), `net_sales` from 114425.11 (true) to 113903.78 (if believed)
  Orders in this store that carry it (first 12): #9788-US, #10032-US, #10313-US, #10334-US, #10984-US, #11143-US, #11647-US, #11901-US, #12016-US, #12194-US, #12772-US, #12918-US
- **return_status** moves `returns` from 7988.76 (true) to 8510.09 (if believed), `net_sales` from 114425.11 (true) to 113903.78 (if believed)
  Orders in this store that carry it (first 12): #9788-US, #10032-US, #10313-US, #10334-US, #10984-US, #11143-US, #11647-US, #11901-US, #12016-US, #12194-US, #12772-US, #12918-US
- **no_feed** moves `orders` from 2243 (true) to 2182 (if believed), `gross_sales` from 131189.47 (true) to 128399.84 (if believed), `discounts` from 8775.6 (true) to 8562.93 (if believed), `returns` from 7988.76 (true) to 6054.14 (if believed), `net_sales` from 114425.11 (true) to 113782.77 (if believed), `shipping` from 12434.45 (true) to 12044.4 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `orders` from 2243 (true) to 2775 (if believed), `gross_sales` from 131189.47 (true) to 187866.44 (if believed), `discounts` from 8775.6 (true) to 65452.57 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US
- **shipping_basis** moves `shipping` from 12434.45 (true) to 12479.15 (if believed)
  Orders in this store that carry it (first 12): #9056-US, #9074-US, #9111-US, #9128-US, #9450-US, #9559-US, #9619-US, #9634-US, #9690-US, #9989-US, #10021-US, #10253-US

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
