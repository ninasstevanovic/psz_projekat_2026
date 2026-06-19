import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
import time
import math
from config import KATEGORIJE, PAGE_SIZE, HEADERS
from emmezeta_api import dohvati_stranicu, izvuci_proizvode, ukupan_broj_proizvoda
from emmezeta_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

BASE_URL = "https://www.emmezeta.rs"

kat = next((k for k in KATEGORIJE if k["naziv"] == "zamrzivaci"), None)
if not kat:
    print("Kategorija 'zamrzivaci' nije pronađena u config.py")
    sys.exit(1)

print(f"Kategorija: {kat['naziv']} (search: '{kat['search']}')")

odgovor = dohvati_stranicu(kat["search"], 1)
ukupno = ukupan_broj_proizvoda(odgovor)
proizvodi = izvuci_proizvode(odgovor)
broj_strana = math.ceil(ukupno / PAGE_SIZE)

print(f"Ukupno proizvoda: {ukupno}, strana: {broj_strana}")
print(f"Obrađujem samo prvu stranicu ({len(proizvodi)} proizvoda)\n")

sacuvano = 0

for i, gql_proizvod in enumerate(proizvodi, 1):
    url = f"{BASE_URL}/{gql_proizvod['url_key']}.html"
    print(f"[{i}/{len(proizvodi)}] {url}")

    try:
        r = requests.get(url, headers=HEADERS)
        r.encoding = "utf-8"
        r.raise_for_status()

        parsed = parsiraj_proizvod(r.text, url, gql_proizvod, kat["kategorija"], kat["tip_proizvoda"])
        sacuvaj_proizvod(parsed)
        sacuvano += 1
        print(f"  OK: {parsed['naziv']}")
    except Exception as e:
        print(f"  GREŠKA: {e}")

    time.sleep(1)

print(f"\nSačuvano: {sacuvano}/{len(proizvodi)}")
