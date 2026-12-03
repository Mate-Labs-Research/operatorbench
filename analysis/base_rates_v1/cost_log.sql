-- Cost log: bytes billed by this run's queries = jobs by this user since the run started (2026-12-03 00:20 UTC) whose text
-- begins with the marker "-- base_rates_v1/<file>" that run_sql.py adds. Metadata only: no query text is output.
-- A job does not see itself in this view, so the last run of this query (about 0.02 GB) is not in its own output.
SELECT FORMAT_TIMESTAMP('%Y-%m-%d %H:%M:%S', creation_time) AS started_utc,
  REGEXP_EXTRACT(query, r'^-- base_rates_v1/([A-Za-z0-9_.]+\.sql)') AS query_file,
  state, IFNULL(error_result.reason, '') AS error_reason,
  total_bytes_billed AS bytes_billed, ROUND(total_bytes_billed / 1e9, 3) AS gb_billed
FROM `region-us`.INFORMATION_SCHEMA.JOBS_BY_USER
WHERE creation_time >= TIMESTAMP '2026-12-03 00:20:00'
  AND job_type = 'QUERY'
  AND STARTS_WITH(query, '-- base_rates_v1/')
ORDER BY creation_time
