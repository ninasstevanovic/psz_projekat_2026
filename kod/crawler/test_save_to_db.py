import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

import requests
from gigatron_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search/category-1/tv-audio-video/category-2/televizori/trade-policy/1?count=24&page=1"

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
response.raise_for_status()

prvi_proizvod = response.json()["products"][0]

parsed = parsiraj_proizvod(prvi_proizvod, "televizori", "televizor")

sacuvaj_proizvod(parsed)

print(f"Sačuvan proizvod: {parsed['naziv']}")
