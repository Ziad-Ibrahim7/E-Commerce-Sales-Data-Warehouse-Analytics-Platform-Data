# Save the cleaned DataFrames as Silver Delta tables
for name, df in {"orders": orders, "customers": customers, "order_items": items,
                 "payments": payments, "reviews": reviews, "products": products,
                 "sellers": sellers_raw, "geolocation": geo,
                 "product_categories": mongo_df}.items():
    register(df, "silver", SILVER, name)
