SELECT d.year, d.month, d.month_name, ROUND(SUM(f.price),2) AS sales, COUNT(DISTINCT f.order_id) AS orders
FROM olist_spark_workspace7_7405610782601626.gold.fact_sales f
JOIN olist_spark_workspace7_7405610782601626.gold.dim_date d ON f.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month