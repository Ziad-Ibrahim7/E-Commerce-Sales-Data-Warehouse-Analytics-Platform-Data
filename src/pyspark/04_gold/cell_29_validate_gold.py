display(spark.sql(f"SHOW TABLES IN {CATALOG}.gold"))
display(dbutils.fs.ls(gold_path))

display(spark.sql(f"""
SELECT ROUND(SUM(price), 2) AS total_sales,
       ROUND(SUM(freight_value), 2) AS total_freight,
       COUNT(DISTINCT order_id) AS orders
FROM {CATALOG}.gold.fact_sales
"""))