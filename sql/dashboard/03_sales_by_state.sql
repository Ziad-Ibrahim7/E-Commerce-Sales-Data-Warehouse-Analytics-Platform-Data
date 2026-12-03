-- sales_by_state
SELECT c.customer_state, ROUND(SUM(f.price),2) AS sales
FROM olist_spark_workspace7_7405610782601626.gold.fact_sales f JOIN olist_spark_workspace7_7405610782601626.gold.dim_customers c ON f.customer_id = c.customer_id
GROUP BY c.customer_state ORDER BY sales DESC LIMIT 10