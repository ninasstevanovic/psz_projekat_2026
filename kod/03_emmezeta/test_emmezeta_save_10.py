import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
import time
from emmezeta_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

GRAPHQL_URL = "https://www.emmezeta.rs/graphql"
BASE_URL = "https://www.emmezeta.rs"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
}

query = """
{
  products(search: "televizor" pageSize: 10 currentPage: 1) {
    items {
      name
      sku
      url_key
      prices {
        label
        amount
        price_type
      }
    }
  }
}
"""

print("Preuzimam GraphQL listu proizvoda...")
gql_response = requests.post(GRAPHQL_URL, json={"query": query}, headers=HEADERS)
gql_response.raise_for_status()

proizvodi = gql_response.json()["data"]["products"]["items"]
print(f"Pronađeno {len(proizvodi)} proizvoda\n")

sacuvano = 0

for i, gql_proizvod in enumerate(proizvodi, 1):
    url = f"{BASE_URL}/{gql_proizvod['url_key']}.html"
    print(f"[{i}/{len(proizvodi)}] {url}")

    try:
        r = requests.get(url, headers=HEADERS)
        r.encoding = "utf-8"
        r.raise_for_status()

        parsed = parsiraj_proizvod(r.text, url, gql_proizvod, "televizori", "televizor")
        sacuvaj_proizvod(parsed)
        sacuvano += 1
        print(f"  OK: {parsed['naziv']}")
    except Exception as e:
        print(f"  GREŠKA: {e}")

    time.sleep(1)

print(f"\nSačuvano: {sacuvano}/{len(proizvodi)}")
