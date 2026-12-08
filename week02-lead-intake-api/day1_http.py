import requests

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "week01-weather-alerts"))
from http_client import get_json


BASE = "https://jsonplaceholder.typicode.com"

r = requests.get(f"{BASE}/users/1", timeout=10)
print(r.status_code, r.headers["Content-Type"])
user = r.json()
print(user["name"], "-", user["address"]["city"])

new_post = {"title": "Plot for sale in Bahria Town", "body": "5 marla", "userId": 1}
r = requests.post(f"{BASE}/posts", json=new_post, timeout=10)
print(r.status_code, r.json())

r = requests.patch(f"{BASE}/posts/1", json={"title": "New title"}, timeout=10)
print(r.status_code, r.json()["title"])

r = requests.delete(f"{BASE}/posts/1", timeout=10)
print(r.status_code)

print("\n--- All 10 users ---")
users = requests.get(f"{BASE}/users", timeout=10).json()
for u in users:
    print(f"{u['name']} - {u['address']['city']}")
print("\n--- User 3 posts count ---")
r = requests.get(f"{BASE}/posts", params={"userId": 3}, timeout=10)
posts = r.json()
print("Total posts by user 3:", len(posts))
print("\n--- Exercise 3: Only id + json= vs data= ---")
res_json = requests.post(
    f"{BASE}/posts",
    json={"title": "Test", "body": "Hi", "userId": 1},
    timeout=10,
)
print("With json= -> status:", res_json.status_code, "id:", res_json.json()["id"])

res_data = requests.post(
    f"{BASE}/posts",
    data={"title": "Test", "body": "Hi", "userId": 1},
    timeout=10,
)
print(
    "With data= -> status:",
    res_data.status_code,
    "sent Content-Type:",
    res_data.request.headers.get("Content-Type"),
)
print("\n--- Exercise 4: 404 handling ---")
r_missing = requests.get(f"{BASE}/posts/9999", timeout=10)
if r_missing.status_code == 404:
    print("Post 9999 does not exist.")
else:
    r_missing.raise_for_status()
    print(r_missing.json())
print("\n--- Exercise 5: Reuse Week 1 get_json ---")
user_2 = get_json(f"{BASE}/users/2")
print("Reused get_json ->", user_2["name"], "-", user_2["address"]["city"])
