import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_all_repos(org, per_page=30, max_pages=5):
    """Follow GitHub's pagination until there are no more pages."""
    url = f"https://api.github.com/orgs/{org}/repos"
    params = {"per_page": per_page, "sort": "updated"}
    headers = {"Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repos, page = [], 0
    while url and page < max_pages:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        r.raise_for_status()
        print("page", page + 1, "remaining requests:", r.headers.get("X-RateLimit-Remaining"))
        repos += r.json()
        url = r.links.get("next", {}).get("url")  # next page ka URL
        params = None  # next URL mein params pehle se hote hain
        page += 1
    return repos


repos = get_all_repos("python", per_page=10, max_pages=3)
print(len(repos), "repos")
for repo in repos[:5]:
    print(f"{repo['name']:<25} stars={repo['stargazers_count']}")
import csv
import time


def get_with_rate_limit(url, params=None, headers=None, max_tries=5):
    for attempt in range(1, max_tries + 1):
        r = requests.get(url, params=params, headers=headers, timeout=10)
        if r.status_code != 429:
            r.raise_for_status()
            return r
        wait = int(r.headers.get("Retry-After", 2 ** attempt))
        print(f"429 received, waiting {wait}s (attempt {attempt})")
        time.sleep(wait)
    raise RuntimeError("Still rate-limited after retries")


print("\n--- Exercise: Top 10 fastapi repos to CSV ---")
fastapi_repos = get_all_repos("fastapi", per_page=30, max_pages=5)
top_10 = sorted(fastapi_repos, key=lambda r: r["stargazers_count"], reverse=True)[:10]

with open("top_repos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "stars", "url"])
    for repo in top_10:
        writer.writerow([repo["name"], repo["stargazers_count"], repo["html_url"]])

print("Saved top_repos.csv with", len(top_10), "rows.")
for repo in top_10:
    print(f"{repo['name']:<25} stars={repo['stargazers_count']}")
