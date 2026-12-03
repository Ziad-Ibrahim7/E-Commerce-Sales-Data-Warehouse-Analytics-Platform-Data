def add_delivery_metrics(df):
    return (df
        .withColumn("actual_delivery_time",    F.datediff("order_delivered_customer_date", "order_purchase_timestamp"))
        .withColumn("estimated_delivery_time", F.datediff("order_estimated_delivery_date", "order_purchase_timestamp"))
        .withColumn("delay_time", F.col("actual_delivery_time") - F.col("estimated_delivery_time"))
        .withColumn("is_delayed", F.col("delay_time") > 0))

orders = add_delivery_metrics(orders)
orders.printSchema()