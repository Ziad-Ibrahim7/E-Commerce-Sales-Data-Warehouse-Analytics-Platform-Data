from pyspark.sql import functions as F

gold_path = "abfss://olistdata@olistdatastorageaccount6.dfs.core.windows.net/Gold"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.gold")

def save_gold(df, name):
    df.write.format("delta").mode("overwrite").save(f"{gold_path}/{name}")
    spark.sql(f"""
        CREATE TABLE IF NOT EXISTS {CATALOG}.gold.{name}
        USING DELTA LOCATION '{gold_path}/{name}'
    """)
    display(spark.sql(f"SELECT COUNT(*) AS rows FROM {CATALOG}.gold.{name}"))
