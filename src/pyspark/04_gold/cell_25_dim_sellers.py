dim_sellers = (
    sellers_raw
    .filter(F.col("seller_id").isNotNull())
    .select("seller_id", "seller_zip_code_prefix", "seller_city", "seller_state")
    .dropDuplicates(["seller_id"])
)
print(dim_sellers.count())   # حوالي 3,095
save_gold(dim_sellers, "dim_sellers")