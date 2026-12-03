ZIP = "geolocation_zip_code_prefix"

def clean_geolocation(raw):
    df = trim_all(raw).na.drop("all")
    df = (df
        .withColumn(ZIP, F.lpad(ZIP, 5, "0"))
        .withColumn("geolocation_lat", to_num("geolocation_lat", "double"))
        .withColumn("geolocation_lng", to_num("geolocation_lng", "double"))
        .withColumn("geolocation_city",  norm_text("geolocation_city"))
        .withColumn("geolocation_state", F.upper(F.col("geolocation_state"))))

    df = drop_null_keys(df, "geolocation", [ZIP, "geolocation_lat", "geolocation_lng"])
    df = drop_where(df, "geolocation", "coordinates outside Brazil",
                    ~(F.col("geolocation_lat").between(-34, 6) & F.col("geolocation_lng").between(-74, -34)))

    n_before = df.count()
    top_city = (df.groupBy(ZIP, "geolocation_city", "geolocation_state").count()
        .withColumn("rn", F.row_number().over(Window.partitionBy(ZIP).orderBy(F.desc("count"))))
        .filter("rn = 1").select(ZIP, "geolocation_city", "geolocation_state"))
    coords = df.groupBy(ZIP).agg(F.avg("geolocation_lat").alias("geolocation_lat"),
                                 F.avg("geolocation_lng").alias("geolocation_lng"))
    out = coords.join(top_city, ZIP)
    log("geolocation", "rows collapsed to one per zip prefix", n_before - out.count())
    return out

geo = clean_geolocation(geo_raw)