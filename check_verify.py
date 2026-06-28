import requests
import json

username = "NareshRBux889"  # Replace with your IG username
url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
headers = {"User-Agent": "Instagram 274.0.0.16.73 Android"}

response = requests.get(url, headers=headers)
data = response.json()
is_verified = data['data']['user']['is_verified']

print(f"Account: {NareshRBux889}")
print(f"Verified (Blue Badge): {is_verified}")