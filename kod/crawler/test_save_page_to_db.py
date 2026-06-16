import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

import requests
from gigatron_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search/category-1/tv-audio-video/category-2/televizori/trade-policy/1?count=24&page=1"

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
response.raise_for_status()

proizvodi = response.json()["products"]

sacuvano = 0
for proizvod in proizvodi:
    parsed = parsiraj_proizvod(proizvod, "televizori", "televizor")
    sacuvaj_proizvod(parsed)
    sacuvano += 1

print(f"Sačuvano proizvoda: {sacuvano}")
