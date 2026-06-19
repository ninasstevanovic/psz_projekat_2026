import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
import re
import time
from tehnomedia_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

SITEMAP_URL = "https://www.tehnomedia.rs/get/sitemap_proizvodi.php"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

print("Preuzimam sitemap...")
response = requests.get(SITEMAP_URL, headers=headers)
response.raise_for_status()

svi_url = re.findall(r"<loc>(https://www\.tehnomedia\.rs/[^<]+)</loc>", response.text)
televizori = [url for url in svi_url if "/televizor/" in url]

print(f"Pronađeno URL-ova: {len(televizori)}")

sacuvano = 0
greske = 0

for i, url in enumerate(televizori, 1):
    print(f"  [{i}/{len(televizori)}] {url}")
    try:
        r = requests.get(url, headers=headers)
        r.raise_for_status()
        parsed = parsiraj_proizvod(r.text, url, "televizori", "televizor")
        sacuvaj_proizvod(parsed)
        sacuvano += 1
    except Exception as e:
        print(f"    GREŠKA: {e}")
        greske += 1

    time.sleep(1)

print(f"\nGotovo. Sačuvano: {sacuvano}, greške: {greske}")
