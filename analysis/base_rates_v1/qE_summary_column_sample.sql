-- Mechanism 12 (summary-column disagreement), on a random sample of 40 study stores (seed 20261202) with >= 300 October orders.
-- For each customer with an order created 1-30 Oct 2026: customer_number_of_orders on that order row vs the number of that
-- customer's orders in the store's full history in this table. Scalar columns only (customer_id is aggregated, never output).
WITH h AS (
  SELECT merchant_id, customer_id, id, processed_at, created_at, cancelled_at, customer_number_of_orders AS col_n
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __M12_SAMPLE__
    AND created_at >= TIMESTAMP '2010-01-01' AND created_at < TIMESTAMP '2026-12-01' AND NOT test
), hist AS (
  SELECT merchant_id, customer_id, COUNT(*) AS hist_n, COUNTIF(cancelled_at IS NULL) AS hist_n_noncancel, MIN(processed_at) AS first_processed
  FROM h WHERE customer_id IS NOT NULL GROUP BY 1, 2
), win AS (
  SELECT h.*, ROW_NUMBER() OVER (PARTITION BY merchant_id, customer_id ORDER BY created_at DESC) AS rn_desc,
    COUNT(*) OVER (PARTITION BY merchant_id, customer_id) AS win_n,
    COUNT(DISTINCT col_n) OVER (PARTITION BY merchant_id, customer_id) AS distinct_col_values
  FROM h WHERE created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND customer_id IS NOT NULL
), ord AS (
  -- order level: is this the customer's first order by the column, and by the history in the table?
  SELECT w.merchant_id, w.id, w.col_n, (w.processed_at = x.first_processed) AS first_by_history, x.hist_n
  FROM win w JOIN hist x USING (merchant_id, customer_id)
), cust AS (
  SELECT w.merchant_id, w.customer_id, w.col_n AS col_latest, w.win_n, w.distinct_col_values, x.hist_n, x.hist_n_noncancel
  FROM win w JOIN hist x USING (merchant_id, customer_id) WHERE w.rn_desc = 1
), span AS (
  SELECT merchant_id, MIN(processed_at) AS first_order_in_table, COUNTIF(created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31') AS oct_orders,
    COUNTIF(created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND customer_id IS NULL) AS oct_orders_no_customer
  FROM h GROUP BY 1
)
SELECT c.merchant_id,
  ANY_VALUE(s.first_order_in_table) AS first_order_in_table, ANY_VALUE(s.oct_orders) AS oct_orders, ANY_VALUE(s.oct_orders_no_customer) AS oct_orders_no_customer,
  COUNT(*) AS customers,
  COUNTIF(col_latest = hist_n) AS col_equals_history, COUNTIF(col_latest > hist_n) AS col_above_history, COUNTIF(col_latest < hist_n) AS col_below_history,
  COUNTIF(col_latest IS NULL) AS col_null,
  COUNTIF(col_latest = hist_n_noncancel) AS col_equals_history_noncancel,
  COUNTIF(win_n >= 2) AS customers_2plus_oct, COUNTIF(win_n >= 2 AND distinct_col_values > 1) AS customers_2plus_inconsistent,
  ANY_VALUE(o.orders) AS orders, ANY_VALUE(o.new_by_col) AS orders_new_by_col, ANY_VALUE(o.new_by_hist) AS orders_new_by_hist,
  ANY_VALUE(o.disagree) AS orders_new_disagree, ANY_VALUE(o.col1_not_first) AS orders_col1_not_first, ANY_VALUE(o.first_col_gt1) AS orders_first_col_gt1,
  ANY_VALUE(o.first_col_gt1_later_orders) AS orders_first_col_gt1_later_orders, ANY_VALUE(o.first_col_gt1_no_other_orders) AS orders_first_col_gt1_no_other_orders
FROM cust c
JOIN span s USING (merchant_id)
JOIN (SELECT merchant_id, COUNT(*) AS orders, COUNTIF(col_n = 1) AS new_by_col, COUNTIF(first_by_history) AS new_by_hist,
        COUNTIF((col_n = 1) != first_by_history) AS disagree, COUNTIF(col_n = 1 AND NOT first_by_history) AS col1_not_first,
        COUNTIF(first_by_history AND col_n > 1) AS first_col_gt1,
        COUNTIF(first_by_history AND col_n > 1 AND hist_n > 1) AS first_col_gt1_later_orders,
        COUNTIF(first_by_history AND col_n > 1 AND hist_n = 1) AS first_col_gt1_no_other_orders
      FROM ord GROUP BY 1) o USING (merchant_id)
GROUP BY c.merchant_id
ORDER BY c.merchant_id
