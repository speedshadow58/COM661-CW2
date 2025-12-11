from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['steamDB']  # Correct database name
collection = db['steamGames']

# Check a few games to see what price data exists
print("Checking price data in MongoDB...")
print("-" * 50)

sample_games = list(collection.find({}, {'appid': 1, 'name': 1, 'metadata.price': 1}).limit(5))

for game in sample_games:
    appid = game.get('appid')
    name = game.get('name')
    price = game.get('metadata', {}).get('price')
    print(f"AppID {appid}: {name}")
    print(f"  MongoDB price: {price}")
    print()

# Check how many games have prices
with_price = collection.count_documents({'metadata.price': {'$exists': True, '$ne': None}})
total = collection.count_documents({})
print(f"Games with prices in MongoDB: {with_price:,} / {total:,}")
