mongo_data = pd.DataFrame(list(mydatabase["product_categories"].find({}, {"_id": 0})))
mongo_df = spark.createDataFrame(mongo_data)

print(mongo_data.shape)
mongo_df.printSchema()