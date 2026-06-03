from database.connection import MongoDB

db = MongoDB.connect()

print("Collections:", db.list_collection_names())

print("Scorecards count:",
      db.scorecards.count_documents({}))