import requests

print("Testing sentiment endpoint...")
print("-" * 50)

response = requests.get('http://localhost:5000/api/v1.0/games/advanced/sentiment?limit=4')
print(f"Status: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    games = data.get('data', [])
    print(f"Returned {len(games)} games\n")
    
    for game in games:
        print(f"Game: {game.get('name')}")
        print(f"  AppID: {game.get('appid')}")
        print(f"  Positive: {game.get('positive_percent')}%")
        print(f"  Negative: {game.get('negative_percent')}%")
        print(f"  Price: £{game.get('metadata', {}).get('price', 'N/A')}")
        print()
else:
    print(f"Error: {response.text}")
