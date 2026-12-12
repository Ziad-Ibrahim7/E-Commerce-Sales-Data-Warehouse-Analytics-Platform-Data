fact_orders = (
    orders
    .withColumn("purchase_ts", F.to_timestamp("order_purchase_timestamp"))
    .withColumn("purchase_date", F.to_date("purchase_ts"))
    .withColumn("purchase_hour", F.hour("purchase_ts"))
    .withColumn("purchase_dayofweek", F.dayofweek("purchase_ts"))
    .withColumn("actual_delivery_time",
        F.datediff(F.to_date("order_delivered_customer_date"), F.col("purchase_date")))
    .withColumn("estimated_delivery_time",
        F.datediff(F.to_date("order_estimated_delivery_date"), F.col("purchase_date")))
    .withColumn("delay_time",
        F.datediff(F.to_date("order_delivered_customer_date"), F.to_date("order_estimated_delivery_date")))
    .withColumn("is_delayed", F.col("delay_time") > 0)
    .withColumn("date_key", F.date_format("purchase_date", "yyyyMMdd").cast("int"))
    .dropDuplicates(["order_id"])
    .drop("purchase_ts")
)
print(fact_orders.count())   # 99,441
save_gold(fact_orders, "fact_orders")