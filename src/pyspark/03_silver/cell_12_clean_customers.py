def clean_customers(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "customers", ["customer_id", "customer_unique_id"])
    df = (df
        .withColumn("customer_zip_code_prefix", F.lpad("customer_zip_code_prefix", 5, "0"))
        .withColumn("customer_city",  norm_text("customer_city"))
        .withColumn("customer_state", F.upper(F.col("customer_state"))))
    df = drop_where(df, "customers", "invalid state (not 2 letters)", F.length("customer_state") != 2)
    return drop_dupes(df, "customers", ["customer_id"])

customers = clean_customers(customers_raw)
