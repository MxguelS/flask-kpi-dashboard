import os
from pymongo import MongoClient
from database.config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client[os.getenv('MONGO_DB', 'kpi_dashboard')]
