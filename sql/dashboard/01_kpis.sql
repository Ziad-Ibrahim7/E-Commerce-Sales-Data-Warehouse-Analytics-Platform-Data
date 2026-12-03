-- kpis
SELECT
  ROUND(SUM(price), 2) AS total_sales,
  ROUND(SUM(freight_value), 2) AS total_freight,
  COUNT(DISTINCT order_id) AS orders
FROM
  olist_spark_workspace7_7405610782601626.gold.fact_sales