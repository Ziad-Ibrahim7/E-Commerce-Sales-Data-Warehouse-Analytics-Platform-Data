def clean_reviews(raw):
    df = trim_all(raw).na.drop("all")
    df = drop_null_keys(df, "reviews", ["review_id", "order_id"])
    df = (df
        .withColumn("review_score", to_num("review_score", "int"))
        .withColumn("review_creation_date",    to_ts("review_creation_date"))
        .withColumn("review_answer_timestamp", to_ts("review_answer_timestamp")))
    # Rows broken by multi-line comments end up with a bad score or a bad date.
    df = drop_where(df, "reviews", "score outside 1-5 (malformed row)",
                    F.col("review_score").isNull() | ~F.col("review_score").between(1, 5))
    df = drop_where(df, "reviews", "missing review_creation_date (malformed row)",
                    F.col("review_creation_date").isNull())
    return drop_dupes(df, "reviews", ["review_id", "order_id"])

reviews = clean_reviews(reviews_raw)