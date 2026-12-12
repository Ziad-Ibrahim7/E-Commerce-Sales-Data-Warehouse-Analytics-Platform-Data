base = "abfss://olistdata@olistdatastorageaccount6.dfs.core.windows.net/Bronze"

customer_df = (
    spark.read
    .format("csv")
    .option("header", "true")
    .load(f"{base}/olist_customers_dataset.csv")
)

display(customer_df)