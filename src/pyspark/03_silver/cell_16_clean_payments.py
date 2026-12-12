def clean_payments(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "payments", ["order_id"])
    df = (df
        .withColumn("payment_type", F.lower(F.col("payment_type")))
        .withColumn("payment_sequential",   to_num("payment_sequential", "int"))
        .withColumn("payment_installments", to_num("payment_installments", "int"))
        .withColumn("payment_value",        to_num("payment_value", "double")))
    df = drop_where(df, "payments", "payment_type = not_defined", F.col("payment_type") == "not_defined")
    df = drop_where(df, "payments", "payment_value missing or negative",
                    F.col("payment_value").isNull() | (F.col("payment_value") < 0))
    log("payments", "fixed: installments < 1 -> 1", df.filter(F.col("payment_installments") < 1).count())
    df = df.withColumn("payment_installments", F.greatest(F.col("payment_installments"), F.lit(1)))
    return drop_dupes(df, "payments", ["order_id", "payment_sequential"])

payments = clean_payments(payments_raw)