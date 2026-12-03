-- delivery
SELECT ROUND(AVG(actual_delivery_time),1) AS avg_delivery_days,
       ROUND(100*AVG(CASE WHEN is_delayed THEN 1 ELSE 0 END),1) AS delayed_pct
FROM olist_spark_workspace7_7405610782601626.gold.fact_orders WHERE order_status = 'delivered'