if "orders_raw" not in globals():
    import pandas as pd
    from pymongo import MongoClient

    STORAGE_ACCOUNT = "olistdatastorageaccount6"
    CONTAINER       = "olistdata"
    ROOT   = f"abfss://{CONTAINER}@{STORAGE_ACCOUNT}.dfs.core.windows.net"
    BRONZE = f"{ROOT}/Bronze/"
    SILVER = f"{ROOT}/Silver"
    GOLD   = f"{ROOT}/Gold"
    CATALOG = spark.sql("SELECT current_catalog()").first()[0]

    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.silver")
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.gold")

    def read_csv(name, **opts):
        reader = spark.read.format("csv").option("header", "true")
        for k, v in opts.items():
            reader = reader.option(k, v)
        return reader.load(BRONZE + name)

    def register(df, layer, path, name):
        df.write.format("delta").mode("overwrite").save(f"{path}/{name}")
        spark.sql(f"CREATE TABLE IF NOT EXISTS {CATALOG}.{layer}.{name} USING DELTA LOCATION '{path}/{name}'")

    orders_raw    = read_csv("olist_orders_dataset.csv")
    payments_raw  = read_csv("olist_order_payments_dataset.csv")
    items_raw     = read_csv("olist_order_items_dataset.csv")
    customers_raw = read_csv("olist_customers_dataset.csv")
    sellers_raw   = read_csv("olist_sellers_dataset.csv")
    products_raw  = read_csv("olist_products_dataset.csv")
    reviews_raw   = read_csv("olist_order_reviews_dataset.csv", multiLine="true", quote='"', escape='"')
    geo_raw       = read_csv("olist_geolocation_dataset.csv")

    client = MongoClient(host="keiw0k.h.filess.io", port=61034, username="olist_happyruler",
                         password=dbutils.secrets.get("olist", "mongo_password"),
                         authSource="olist_happyruler", serverSelectionTimeoutMS=10000)
    mongo_pdf = pd.DataFrame(list(client["olist_happyruler"]["product_categories"].find({}, {"_id": 0})))
    mongo_df = spark.createDataFrame(mongo_pdf)
    print("Catalog:", CATALOG, "| MongoDB categories:", mongo_pdf.shape)
else:
    print("Raw DataFrames already exist, skipping setup.")
