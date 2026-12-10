import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Requirement 1: Load environment variables
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("API_KEY")

# Requirement 2: Read CSV and write JSON/CSV
csv_file = BASE_DIR /"data"/ "employees.csv"

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

with open(BASE_DIR / "employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

high_earners = [
    emp for emp in employees
    if float(emp["salary"]) > 50000
]

if employees:
    with open(BASE_DIR / "high_earners.csv", "w",
              newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=employees[0].keys()
        )
        writer.writeheader()
        writer.writerows(high_earners)

print("Rows read:", len(employees))
print("High earners:", len(high_earners))

# Requirement 3: API key loaded from .env
print("API key loaded:", bool(API_KEY))

# Requirement 4: GET API and handle errors
url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 users:")

    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

except requests.Timeout:
    print("Error: Request timed out")

except requests.ConnectionError:
    print("Error: Connection failed")

except requests.HTTPError as e:
    print("HTTP Error:", e)

# Test 404 error
try:
    response = requests.get(
        url + "/9999",
        timeout=5
    )
    response.raise_for_status()

except requests.HTTPError:
    print("/users/9999 ->", response.status_code,
          "Not found")

except requests.Timeout:
    print("404 test timed out")

except requests.ConnectionError:
    print("404 test connection failed")

# Requirement 5: Parse nested JSON using .get()
if "users" in locals():
    parsed_users = []

    for user in users:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    with open(BASE_DIR / "users.json", "w",
              encoding="utf-8") as file:
        json.dump(parsed_users, file, indent=4)

    print("Nested JSON saved to users.json")