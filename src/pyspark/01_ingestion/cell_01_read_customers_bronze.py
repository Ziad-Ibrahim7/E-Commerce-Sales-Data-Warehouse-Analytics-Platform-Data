storage_account = "olistdatastorageaccount6"
container = "olistdata"

base = f"abfss://{container}@{storage_account}.dfs.core.windows.net"

# مفيش spark.conf.set، ولا application_id، ولا directory_id، ولا secret
df = spark.read.csv(f"{base}/Bronze/olist_customers_dataset.csv", header=True)
display(df)