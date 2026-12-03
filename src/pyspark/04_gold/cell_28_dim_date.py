b = fact_orders.select(
    F.min("purchase_date").alias("s"),
    F.max(F.to_date("order_estimated_delivery_date")).alias("e")
).first()

dim_date = (
    spark.createDataFrame([(b["s"], b["e"])], ["s", "e"])
    .select(F.explode(F.sequence("s", "e")).alias("date"))
    .withColumn("date_key", F.date_format("date", "yyyyMMdd").cast("int"))
    .withColumn("year", F.year("date"))
    .withColumn("quarter", F.quarter("date"))
    .withColumn("month", F.month("date"))
    .withColumn("month_name", F.date_format("date", "MMMM"))
    .withColumn("day", F.dayofmonth("date"))
    .withColumn("day_of_week", F.dayofweek("date"))
    .withColumn("day_name", F.date_format("date", "EEEE"))
    .withColumn("is_weekend", F.col("day_of_week").isin(1, 7))
)
print(dim_date.count())
save_gold(dim_date, "dim_date")