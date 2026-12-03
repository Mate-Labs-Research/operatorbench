# Solution note: d1014_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `welcome10_new_customers`: 2037
- `welcome10_avg_basket`: 140.7
- `welcome10_discount_total`: 73085.35
- `welcome10_repeat_60d_pct`: 19.29
- `start15_new_customers`: 1656
- `start15_avg_basket`: 171.65
- `start15_discount_total`: 64129.37
- `start15_repeat_60d_pct`: 16.3

## What moves the answer

- **addon** moves `welcome10_avg_basket` from 140.7 (true) to 140.93 (if believed), `start15_avg_basket` from 171.65 (true) to 171.87 (if believed)
- **store_time** moves `welcome10_new_customers` from 2037 (true) to 2031 (if believed), `welcome10_avg_basket` from 140.7 (true) to 140.56 (if believed), `welcome10_discount_total` from 73085.35 (true) to 72933.44 (if believed), `welcome10_repeat_60d_pct` from 19.29 (true) to 19.3 (if believed), `start15_new_customers` from 1656 (true) to 1650 (if believed), `start15_avg_basket` from 171.65 (true) to 171.36 (if believed), `start15_discount_total` from 64129.37 (true) to 64022.21 (if believed)
- **cancel_refund** moves `welcome10_new_customers` from 2037 (true) to 2038 (if believed), `welcome10_avg_basket` from 140.7 (true) to 140.73 (if believed), `welcome10_discount_total` from 73085.35 (true) to 73197.2 (if believed), `welcome10_repeat_60d_pct` from 19.29 (true) to 19.33 (if believed), `start15_new_customers` from 1656 (true) to 1659 (if believed), `start15_avg_basket` from 171.65 (true) to 171.62 (if believed), `start15_discount_total` from 64129.37 (true) to 64469.32 (if believed), `start15_repeat_60d_pct` from 16.3 (true) to 16.34 (if believed)
  Orders in this store that carry it (first 12): #1542, #2062, #4403, #4613, #4721, #4933, #6741, #7638, #7887, #8278, #9943, #10017
- **no_feed** moves `welcome10_new_customers` from 2037 (true) to 1986 (if believed), `welcome10_avg_basket` from 140.7 (true) to 142.23 (if believed), `welcome10_discount_total` from 73085.35 (true) to 71882.3 (if believed), `welcome10_repeat_60d_pct` from 19.29 (true) to 18.83 (if believed), `start15_new_customers` from 1656 (true) to 1621 (if believed), `start15_avg_basket` from 171.65 (true) to 172.22 (if believed), `start15_discount_total` from 64129.37 (true) to 63198.55 (if believed), `start15_repeat_60d_pct` from 16.3 (true) to 15.85 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `welcome10_new_customers` from 2037 (true) to 2036 (if believed), `welcome10_avg_basket` from 140.7 (true) to 140.5 (if believed), `welcome10_discount_total` from 73085.35 (true) to 73010.56 (if believed), `welcome10_repeat_60d_pct` from 19.29 (true) to 20.78 (if believed), `start15_new_customers` from 1656 (true) to 1653 (if believed), `start15_avg_basket` from 171.65 (true) to 171.68 (if believed), `start15_discount_total` from 64129.37 (true) to 64063.82 (if believed), `start15_repeat_60d_pct` from 16.3 (true) to 18.57 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
