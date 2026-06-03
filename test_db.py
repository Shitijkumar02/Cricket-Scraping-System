from database.connection import MongoDB

db = MongoDB.connect()

print(db.name)

MongoDB.close()