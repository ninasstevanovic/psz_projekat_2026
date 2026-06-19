import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
from neptun_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

URL = "https://www.neptun.rs/bela-tehnika/frizideri/beko-b1854n-ugradni-frizider-sa-jednim-vratima"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=HEADERS)
response.raise_for_status()

parsed = parsiraj_proizvod(response.text, URL, "frizideri", "frizider")

sacuvaj_proizvod(parsed)

print(f"Sačuvan proizvod: {parsed['naziv']}")
