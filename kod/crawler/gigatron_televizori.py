import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

import requests
import time
from gigatron_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

BASE_URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search/category-1/tv-audio-video/category-2/televizori/trade-policy/1"
COUNT = 24

def dohvati_stranicu(page):
    url = f"{BASE_URL}?count={COUNT}&page={page}"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    return response.json()

prva_stranica = dohvati_stranicu(1)
ukupno_proizvoda = prva_stranica["recordsFiltered"]
ukupno_stranica = -(-ukupno_proizvoda // COUNT)

print(f"Ukupno proizvoda: {ukupno_proizvoda}, stranica: {ukupno_stranica}")

sacuvano = 0

for page in range(1, ukupno_stranica + 1):
    print(f"Stranica {page}/{ukupno_stranica}...")

    if page == 1:
        data = prva_stranica
    else:
        data = dohvati_stranicu(page)

    for proizvod in data["products"]:
        parsed = parsiraj_proizvod(proizvod, "televizori", "televizor")
        sacuvaj_proizvod(parsed)
        sacuvano += 1

    if page < ukupno_stranica:
        time.sleep(1)

print(f"Gotovo. Sačuvano proizvoda: {sacuvano}")
