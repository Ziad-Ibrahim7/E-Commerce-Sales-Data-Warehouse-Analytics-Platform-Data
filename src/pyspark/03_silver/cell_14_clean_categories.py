def clean_categories(df):
    df = trim_all(df).withColumn("product_category_name", F.lower(F.col("product_category_name")))
    df = drop_null_keys(df, "categories", ["product_category_name"])
    return drop_dupes(df, "categories", ["product_category_name"])

mongo_df = clean_categories(mongo_df)