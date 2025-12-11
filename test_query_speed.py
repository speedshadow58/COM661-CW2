from pymongo import MongoClient
import time

client = MongoClient('mongodb://localhost:27017/')
db = client['steam_db']
collection = db['steamGames']

print("Testing query performance...")
print("-" * 50)

# Test 1: Count documents
start = time.time()
count = collection.count_documents({})
print(f"Total games: {count:,} (took {time.time()-start:.3f}s)")

# Test 2: Simple paginated query (what your API does)
start = time.time()
projection = {
    '_id': 0,
    'appid': 1,
    'name': 1,
    'metadata.price': 1,
    'metadata.developers': 1,
    'metadata.publishers': 1,
    'reviews.positive': 1,
    'reviews.negative': 1,
    'reviews.pct_pos_total': 1
}
results = list(collection.find({}, projection).sort("appid", 1).skip(0).limit(10))
elapsed = time.time() - start
print(f"Fetch 10 games with projection: {elapsed:.3f}s")
print(f"  - Got {len(results)} games")

# Test 3: Check if Steam price enrichment is the bottleneck
print("\nNote: If query is fast but page is slow, the bottleneck is:")
print("  - Steam API price enrichment (external API calls)")
print("  - Network latency")
print("  - Frontend rendering")
