# importing module
from pymongo import MongoClient
import pandas as pd

hostname = "keiw0k.h.filess.io"
database = "olist_happyruler"
port = "61034"
username = "olist_happyruler"
password = dbutils.secrets.get("olist", "mongo_password")  # stored in Databricks secret scope

uri = "mongodb://" + username + ":" + password + "@" + hostname + ":" + port + "/" + database

# Connect with the portnumber and host
client = MongoClient(uri, serverSelectionTimeoutMS=10000)

# Access database
mydatabase = client[database]
mydatabase