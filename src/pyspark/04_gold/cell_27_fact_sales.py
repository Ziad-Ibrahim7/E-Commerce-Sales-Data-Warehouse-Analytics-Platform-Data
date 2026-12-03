fact_sales = (
    items
    .join(
        orders.select(
            "order_id", "customer_id", "order_status",
            F.to_date("order_purchase_timestamp").alias("purchase_date")
        ),
        "order_id", "inner"
    )
    .select("order_id", "order_item_id", "customer_id", "product_id", "seller_id",
            "order_status", "purchase_date", "price", "freight_value", "shipping_limit_date")
    .dropDuplicates(["order_id", "order_item_id"])
    .withColumn("date_key", F.date_format("purchase_date", "yyyyMMdd").cast("int"))
    .withColumn("total_value", F.col("price") + F.col("freight_value"))
)
print(fact_sales.count())   # 112,650
save_gold(fact_sales, "fact_sales")