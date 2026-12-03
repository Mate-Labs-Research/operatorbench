# Solution note: d1014_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_planters`: 1032
- `units_outdoor_decor`: 456
- `units_tools`: 771
- `units_tool_sets`: 49
- `sales_planters`: 50602.2
- `sales_outdoor_decor`: 26645.94
- `sales_tools`: 21056.07
- `sales_tool_sets`: 5622.68

## What moves the answer

- **set_pieces** moves `units_tool_sets` from 49 (true) to 245 (if believed)
  Orders in this store that carry it (first 12): #1223, #1241, #1269, #1283, #1285, #1311, #1330, #1357, #1377, #1420, #1421, #1422
- **store_time** moves `units_planters` from 1032 (true) to 997 (if believed), `units_outdoor_decor` from 456 (true) to 449 (if believed), `units_tools` from 771 (true) to 758 (if believed), `units_tool_sets` from 49 (true) to 46 (if believed), `sales_planters` from 50602.2 (true) to 49042.88 (if believed), `sales_outdoor_decor` from 26645.94 (true) to 26523.69 (if believed), `sales_tools` from 21056.07 (true) to 20915.64 (if believed), `sales_tool_sets` from 5622.68 (true) to 5285.19 (if believed)
- **no_feed** moves `units_planters` from 1032 (true) to 1007 (if believed), `units_outdoor_decor` from 456 (true) to 448 (if believed), `units_tools` from 771 (true) to 764 (if believed), `sales_planters` from 50602.2 (true) to 49320.82 (if believed), `sales_outdoor_decor` from 26645.94 (true) to 26137.02 (if believed), `sales_tools` from 21056.07 (true) to 20807.03 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `units_planters` from 1032 (true) to 1042 (if believed), `units_outdoor_decor` from 456 (true) to 463 (if believed), `units_tools` from 771 (true) to 784 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.
