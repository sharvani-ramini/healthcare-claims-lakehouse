-- Gold: provider utilisation mart (Snowflake/Databricks SQL)
SELECT provider_id, status, COUNT(*) AS claims, SUM(billed) AS billed, SUM(paid) AS paid,
       ROUND(SUM(paid)/NULLIF(SUM(billed),0),3) AS paid_ratio
FROM silver.claims GROUP BY provider_id, status;
-- Advanced SQL: member cohort with window functions
SELECT member_key, service_date, paid,
       SUM(paid) OVER (PARTITION BY member_key ORDER BY service_date) AS cumulative_paid,
       ROW_NUMBER() OVER (PARTITION BY member_key ORDER BY paid DESC) AS claim_rank
FROM silver.claims;
