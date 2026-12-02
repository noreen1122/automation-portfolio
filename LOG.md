# Learning Log

## Week 1 Day 1 (2026-11-22)
Did: Installed Python, VS Code, Git; created automation-portfolio repo and week01-weather-alerts with .venv
Problem:
Fixed by: me
Learned:

## Week 1 Day 2 (2026-11-23)
Did: Completed Day 2 Python exercises (lists, dicts, comprehensions, JSON read/write, PK phone normalization, settings merge, PKR formatting, and assertions) in day2_exercises.py
Problem:
Fixed by:
Learned: Working with lists/dicts, comprehensions, JSON parsing/saving, normalizing Pakistani mobile numbers, and verifying code with assert

## Week 1 Day 3 (2026-11-24)

Did: Built day3_first_call.py for 3-day daily forecasts and row conversion via enumerate, tested Open-Meteo geocoding lookup, and built day3_forecast.py to write a 9-row forecast.csv for Lahore, Karachi, and Islamabad; added *.csv to .gitignore
Problem: Encountered a missing urllib3 dependency in .venv initially and tested city lookup edge cases
Fixed by: Reinstalled requests/dependencies in .venv and verified all 9 forecast rows in forecast.csv
Learned: HTTP requests, query params, status codes, JSON parsing, parallel lists to row dicts with enumerate, geocoding APIs, and writing CSVs with csv.DictWriter

## Week 1 Day 4 (2026-11-26)
Did: Built reusable http_client.py with timeouts, retryable status filtering, and exponential backoff; configured .env and .env.example with python-dotenv; created day4_weather_alerts.py with structured logging and missing-city ValueError handling; tested offline/Wi-Fi-off behavior
Problem: Verified that missing/unknown city names fail lookups and offline networks raise NameResolutionError/ConnectionError
Fixed by: Raised ValueError("City not found: ...") and caught it in the city loop so other cities continue, while retrying transient errors with 2s/4s back-off and logging clear errors
Learned: Timeout discipline, retrying only transient errors (429/5xx/network), exponential back-off, structured logging instead of print, and keeping secrets/settings in .env while committing .env.example

## Week 1 Day 5 (2026-11-26)
Did: Created feature/project-readme branch, wrote week01-weather-alerts/README.md, pushed branch, opened and reviewed a Pull Request on GitHub, merged it into main, and pulled changes locally
Problem: Needed a clean team workflow where main stays stable and documentation is easy for anyone to set up and run
Fixed by: Used feature branch + Pull Request review/merge flow and documented setup, run command, example output, architecture, and lessons learned in README.md
Learned: Feature branch workflow, pull request review, concise imperative commit messages, and writing clear project READMEs


## Week 1 Day 6 (2026-11-26)
Did: Built modular City Weather & Alert Script across http_client.py, weather.py, report.py, and main.py; added unit tests in test_report.py (2 passed with pytest -q); updated README.md with real CLI output
Problem: Needed clean separation of concerns, CLI options (--cities, --days, --out), dynamic CSV output (weather_YYYYMMDD.csv), threshold alerts, and offline-testable rules
Fixed by: Separated API fetching (weather.py), alert/CSV logic (report.py), and CLI/env orchestration (main.py), then verified with pytest and git check-ignore
Learned: Modular architecture, separation of concerns, argparse CLI design, CSV DictWriter export, and unit testing pure functions with pytest



## Week 1 Day 7 – Self-Check Quiz


1. **Virtual environment:** Har project ke packages aur versions ko baqi projects aur system Python se alag rakhta hai taake conflicts na hon.
2. **Git vs GitHub:** Git local version control tool hai jo commits/branches track karta hai; GitHub cloud platform hai jahan repo host hoti hai aur PRs/collaboration hota hai.
3. **`json.loads` vs `json.dumps`:** `json.loads` JSON string ko parh kar Python `dict`/`list` banata hai; `json.dumps` Python `dict`/`list` ko JSON string mein badalta hai.
4. **`404` par retry:** Nahi, kyunki resource/endpoint maujood nahi hai—dobara request bhejne se `404` khud-ba-khud theek nahi hoga.
5. **Retry karne wale status codes:** `429` (rate limit) aur `500`, `502`, `503`, `504` (server/gateway errors), kyunki yeh aksar temporary hote hain aur thori der baad kaam kar sakte hain.
6. **`timeout=` kyun zaroori hai:** Taake network ya server hang hone par script hamesha ke liye ruka na rahe balkay time limit ke baad error/retry handle kar sake.
7. **Exponential back-off:** Har retry ke darmiyan wait time barhate jana (jaise `2s`, `4s`, `8s`) taake overload ya rate-limited server par foran pressure na pare.
8. **`logging` vs `print`:** `logging` timestamp, severity level (`INFO`, `ERROR`), aur logger/module info deta hai aur file/console dono mein bheja ja sakta hai, jo automation ke liye zyada reliable hai.
9. **API key GitHub par push ho jaye to pehla kaam:** Sabse pehle us key ko revoke/disable/rotate karein, phir repo/code se hata kar `.env` mein rakhein (aur zaroorat ho to history bhi clean karein).
10. **Files alag karne ka faida (`weather.py`, `report.py`, `main.py`):** Separation of concerns rehti hai—`weather.py` API data laata hai, `report.py` alerts/CSV banata hai, `main.py` CLI/env sambhalti hai, aur bina internet ke unit tests (`pytest`) likhna aasan hota hai.
