from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['steam_db']
collection = db['steamGames']

print("Current indexes on steamGames collection:")
print("-" * 50)
for idx in collection.list_indexes():
    print(f"Name: {idx['name']}")
    print(f"Keys: {idx.get('key', {})}")
    print()
