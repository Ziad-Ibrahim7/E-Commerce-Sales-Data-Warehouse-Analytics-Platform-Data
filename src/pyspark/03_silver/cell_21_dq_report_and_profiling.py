dq_df = (spark.createDataFrame(DQ_LOG, ["table_name", "rule", "rows_affected"])
         .withColumn("run_at", F.lit(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))))
register(dq_df, "silver", SILVER, "dq_report")
display(dq_df.orderBy("table_name", F.desc("rows_affected")))

for name, df in [("orders", orders), ("customers", customers), ("sellers", sellers_raw), ("products", products),
                 ("items", items), ("payments", payments), ("reviews", reviews), ("geolocation", geo)]:
    print(f"{name:<12} {df.count():>9,} rows")

def null_profile(df, cols):
    n = df.count()
    return df.select([F.round(100 * F.avg(F.col(c).isNull().cast("int")), 2).alias(c) for c in cols]) \
             .withColumn("rows", F.lit(n))

display(null_profile(orders,   ["order_approved_at", "order_delivered_carrier_date", "order_delivered_customer_date"]))
display(null_profile(products, ["product_category_name", "product_weight_g", "product_photos_qty"]))
