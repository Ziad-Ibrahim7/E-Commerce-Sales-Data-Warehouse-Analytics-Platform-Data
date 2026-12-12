def enforce_integrity(orders, customers, items, payments, reviews, products, sellers):
    orders   = keep_matching(orders,   "orders",   customers, "customer_id", "customers")
    items    = keep_matching(items,    "items",    orders,    "order_id",    "orders")
    payments = keep_matching(payments, "payments", orders,    "order_id",    "orders")
    reviews  = keep_matching(reviews,  "reviews",  orders,    "order_id",    "orders")

    # Items pointing to an unknown product / seller are kept (left joins give nulls), but logged.
    log("items", "info: product_id not in products",
        items.join(products.select("product_id"), "product_id", "left_anti").count())
    log("items", "info: seller_id not in sellers",
        items.join(sellers.select("seller_id"), "seller_id", "left_anti").count())
    return orders, items, payments, reviews

orders, items, payments, reviews = enforce_integrity(orders, customers, items, payments, reviews, products, sellers_raw)