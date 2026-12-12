def clean_items(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "items", ["order_id", "order_item_id", "product_id", "seller_id"])
    df = (df
        .withColumn("order_item_id", to_num("order_item_id", "int"))
        .withColumn("price",         to_num("price", "double"))
        .withColumn("freight_value", to_num("freight_value", "double"))
        .withColumn("shipping_limit_date", to_ts("shipping_limit_date")))
    df = drop_where(df, "items", "price missing or <= 0", F.col("price").isNull() | (F.col("price") <= 0))
    df = drop_where(df, "items", "freight missing or negative",
                    F.col("freight_value").isNull() | (F.col("freight_value") < 0))
    return drop_dupes(df, "items", ["order_id", "order_item_id"])

items = clean_items(items_raw)