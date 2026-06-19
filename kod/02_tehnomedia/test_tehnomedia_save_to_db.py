import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
from tehnomedia_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

URL = "https://www.tehnomedia.rs/tv-video-i-foto-tehnika/televizor/fox-42dtv230e.html#data"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

parsed = parsiraj_proizvod(response.text, URL, "televizori", "televizor")

sacuvaj_proizvod(parsed)

print(f"Sačuvan proizvod: {parsed['naziv']}")
