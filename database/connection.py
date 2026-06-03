from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME


class MongoDB:
    _client = None
    _db = None

    @classmethod
    def connect(cls):
        if cls._client is None:
            cls._client = MongoClient(MONGO_URI)
            cls._db = cls._client[DATABASE_NAME]
            print(f"Connected to MongoDB: {DATABASE_NAME}")

        return cls._db

    @classmethod
    def get_db(cls):
        if cls._db is None:
            return cls.connect()

        return cls._db

    @classmethod
    def close(cls):
        if cls._client:
            cls._client.close()
            cls._client = None
            cls._db = None
            print("MongoDB connection closed")