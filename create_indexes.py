from pymongo import MongoClient, ASCENDING, DESCENDING

client = MongoClient('mongodb://localhost:27017/')
db = client['steam_db']
collection = db['steamGames']

print("Creating indexes for steamGames collection...")
print("-" * 50)

# 1. appid - most important (used for lookups)
collection.create_index([("appid", ASCENDING)], unique=True)
print("✓ Created index on: appid (unique)")

# 2. Sorting/filtering fields
collection.create_index([("metadata.price", ASCENDING)])
print("✓ Created index on: metadata.price")

collection.create_index([("reviews.positive", DESCENDING)])
print("✓ Created index on: reviews.positive")

collection.create_index([("reviews.metacritic_score", DESCENDING)])
print("✓ Created index on: reviews.metacritic_score")

collection.create_index([("playtime.peak_ccu", DESCENDING)])
print("✓ Created index on: playtime.peak_ccu")

# 3. Text search on name
collection.create_index([("name", ASCENDING)])
print("✓ Created index on: name")

# 4. Filter fields
collection.create_index([("metadata.genres", ASCENDING)])
print("✓ Created index on: metadata.genres")

collection.create_index([("metadata.tags", ASCENDING)])
print("✓ Created index on: metadata.tags")

collection.create_index([("metadata.developers", ASCENDING)])
print("✓ Created index on: metadata.developers")

print("-" * 50)
print("Indexes created successfully!")
print("\nCurrent indexes:")
for idx in collection.list_indexes():
    print(f"  - {idx['name']}")
