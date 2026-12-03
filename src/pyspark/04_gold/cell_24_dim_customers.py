dim_customers = (
    customers
    .filter(F.col("customer_id").isNotNull())
    .select("customer_id", "customer_unique_id",
            "customer_zip_code_prefix", "customer_city", "customer_state")
    .dropDuplicates(["customer_id"])
)
print(dim_customers.count())   # 99,441
save_gold(dim_customers, "dim_customers")