VALID_STATUS = ["created", "approved", "invoiced", "processing", "shipped",
                "delivered", "unavailable", "canceled"]
ORDER_DATES = ["order_purchase_timestamp", "order_approved_at", "order_delivered_carrier_date",
               "order_delivered_customer_date", "order_estimated_delivery_date"]

def clean_orders(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "orders", ["order_id", "customer_id"])
    df = drop_dupes(df, "orders", ["order_id"])
    df = df.withColumn("order_status", F.lower(F.col("order_status")))
    df = drop_where(df, "orders", "invalid order_status", ~F.col("order_status").isin(VALID_STATUS))

    for c in ORDER_DATES:
        df = df.withColumn(c, to_ts(c))
    df = drop_where(df, "orders", "missing purchase timestamp", F.col("order_purchase_timestamp").isNull())

    # Logical date checks: impossible delivery dates are nulled, the rest is only flagged.
    df = (df
        .withColumn("dq_approved_before_purchase",
                    F.coalesce(F.col("order_approved_at") < F.col("order_purchase_timestamp"), F.lit(False)))
        .withColumn("dq_delivered_before_purchase",
                    F.coalesce(F.col("order_delivered_customer_date") < F.col("order_purchase_timestamp"), F.lit(False)))
        .withColumn("dq_delivered_without_date",
                    (F.col("order_status") == "delivered") & F.col("order_delivered_customer_date").isNull()))

    log("orders", "flag: approved before purchase", df.filter("dq_approved_before_purchase").count())
    log("orders", "fixed: delivery date before purchase -> null", df.filter("dq_delivered_before_purchase").count())
    log("orders", "flag: status delivered but no delivery date", df.filter("dq_delivered_without_date").count())

    return df.withColumn(
        "order_delivered_customer_date",
        F.when(F.col("dq_delivered_before_purchase"), None).otherwise(F.col("order_delivered_customer_date")))

orders = clean_orders(orders_raw)