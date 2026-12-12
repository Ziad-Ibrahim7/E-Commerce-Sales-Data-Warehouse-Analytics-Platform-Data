# Product dimension, enriched with the English category name from MongoDB
dim_products = (
    products
    .join(mongo_df.select("product_category_name", "product_category_name_english"),
          "product_category_name", "left")
    .dropDuplicates(["product_id"])
)
print(dim_products.count())   # expected: 32951
save_gold(dim_products, "dim_products")
