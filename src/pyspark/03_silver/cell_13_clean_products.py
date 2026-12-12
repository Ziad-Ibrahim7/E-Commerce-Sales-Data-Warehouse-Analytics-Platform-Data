PRODUCT_INT_COLS = ["product_name_lenght", "product_description_lenght", "product_photos_qty",
                    "product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"]
PRODUCT_POSITIVE_COLS = ["product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"]

def clean_products(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "products", ["product_id"])
    df = df.withColumn("product_category_name", F.lower(F.col("product_category_name")))

    for c in PRODUCT_INT_COLS:
        df = df.withColumn(c, to_num(c, "int"))

    # Weight and dimensions can never be 0 or negative -> treat as missing.
    for c in PRODUCT_POSITIVE_COLS:
        log("products", f"fixed: {c} <= 0 -> null", df.filter(F.col(c) <= 0).count())
        df = df.withColumn(c, F.when(F.col(c) <= 0, None).otherwise(F.col(c)))

    return drop_dupes(df, "products", ["product_id"])

products = clean_products(products_raw)