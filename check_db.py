from database.connection import MongoDB

db = MongoDB.connect()

collections = db.list_collection_names()

print("Collections:", collections)

matches = list(db.matches.find())

print("Total Matches:", len(matches))

for match in matches[:3]:
    print(match)

MongoDB.close()