from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['steamDB']
collection = db['steamGames']

# Get a few games and check their review data
print("Checking sentiment calculation accuracy...")
print("-" * 50)

games = list(collection.find(
    {"reviews.positive": {"$exists": True}},
    {"appid": 1, "name": 1, "reviews.positive": 1, "reviews.negative": 1, "reviews.pct_pos_total": 1}
).limit(5))

for game in games:
    appid = game.get('appid')
    name = game.get('name')
    reviews = game.get('reviews', {})
    
    pos = int(reviews.get('positive', 0))
    neg = int(reviews.get('negative', 0))
    total = pos + neg
    pct_pos_total = reviews.get('pct_pos_total')  # Steam's official percentage
    
    # Our calculation
    our_calc = round((pos / total) * 100, 2) if total > 0 else 0
    
    print(f"\n{name} (AppID: {appid})")
    print(f"  User Reviews: {pos} positive, {neg} negative")
    print(f"  Our Calculation: {our_calc}% positive")
    print(f"  Steam's Official: {pct_pos_total}% positive")
    print(f"  Match: {'✓' if abs(our_calc - (pct_pos_total or 0)) < 1 else '✗ MISMATCH'}")
