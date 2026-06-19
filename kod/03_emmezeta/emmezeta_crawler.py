import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import argparse
import requests
import time
from config import KATEGORIJE, HEADERS, PAUZA_SEKUNDI
from emmezeta_api import dohvati_sve_proizvode
from emmezeta_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

BASE_URL = "https://www.emmezeta.rs"


def obradi_kategoriju(kat_config):
    print(f"\nKategorija: {kat_config['naziv']}")

    proizvodi, search_ukupno, filter_ukupno = dohvati_sve_proizvode(kat_config)
    print(f"  Search: {search_ukupno}, category_id: {filter_ukupno}, nakon unije: {len(proizvodi)}")

    sacuvano = 0
    greske = 0

    for i, gql_proizvod in enumerate(proizvodi, 1):
        url = f"{BASE_URL}/{gql_proizvod['url_key']}.html"
        print(f"  [{i}/{len(proizvodi)}] {url}")
        try:
            r = requests.get(url, headers=HEADERS)
            r.encoding = "utf-8"
            r.raise_for_status()

            parsed = parsiraj_proizvod(r.text, url, gql_proizvod, kat_config["kategorija"], kat_config["tip_proizvoda"])
            sacuvaj_proizvod(parsed)
            sacuvano += 1
        except Exception as e:
            print(f"    GREŠKA: {e}")
            greske += 1

        time.sleep(PAUZA_SEKUNDI)

    print(f"  Sačuvano: {sacuvano}, greške: {greske}")
    return sacuvano, greske


parser = argparse.ArgumentParser()
parser.add_argument("--kat", help="Naziv kategorije (npr. televizori)")
args = parser.parse_args()

if args.kat:
    kat = next((k for k in KATEGORIJE if k["naziv"] == args.kat), None)
    if not kat:
        print(f"Kategorija '{args.kat}' nije pronađena u config.py")
        sys.exit(1)
    kategorije = [kat]
else:
    kategorije = KATEGORIJE

ukupno_sacuvano = 0
ukupno_gresaka = 0

for kat_config in kategorije:
    s, g = obradi_kategoriju(kat_config)
    ukupno_sacuvano += s
    ukupno_gresaka += g

print(f"\nUkupno sačuvano: {ukupno_sacuvano}, greške: {ukupno_gresaka}")
