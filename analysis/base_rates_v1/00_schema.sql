-- Column paths and types of the orders table (metadata only, no table scan)
SELECT field_path, data_type
FROM `your-gcp-project.shopify.INFORMATION_SCHEMA.COLUMN_FIELD_PATHS`
WHERE table_name = 'graphql_orders_all_v2'
  AND NOT REGEXP_CONTAINS(field_path, r'(?i)(email|phone|first_name|last_name|address1|address2|_city|client_ip|status_page_url)')
ORDER BY field_path
