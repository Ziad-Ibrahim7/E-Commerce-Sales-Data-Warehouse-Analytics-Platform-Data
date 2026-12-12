# Join everything into one wide table (grain: order x item x payment).
# Do not SUM price or payment_value here: one-to-many joins repeat them.
final_orders = (
    orders
    .join(items, "order_id", "left")
    .join(payments, "order_id", "left")
    .join(customers, "customer_id", "left")
    .join(products, "product_id", "left")
    .join(sellers_raw, "seller_id", "left")
    .join(mongo_df.select("product_category_name", "product_category_name_english"),
          "product_category_name", "left")
)
print(final_orders.count(), len(final_orders.columns))   # expected: 118434 41
register(final_orders, "silver", SILVER, "final_orders")
