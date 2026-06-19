import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import argparse
import requests
import time
from config import KATEGORIJE, HEADERS, PAUZA_SEKUNDI
from sitemap import preuzmi_sitemap, izdvoji_url_ove_za_kategoriju, pronadji_kategoriju
from tehnomedia_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod


def obradi_kategoriju(sitemap_text, kat_config):
    url_ovi = izdvoji_url_ove_za_kategoriju(sitemap_text, kat_config)
    print(f"\nKategorija: {kat_config['naziv']} ({len(url_ovi)} URL-ova)")

    sacuvano = 0
    greske = 0

    for i, url in enumerate(url_ovi, 1):
        print(f"  [{i}/{len(url_ovi)}] {url}")
        try:
            r = requests.get(url, headers=HEADERS)
            r.raise_for_status()
            parsed = parsiraj_proizvod(r.text, url, kat_config["kategorija"], kat_config["tip_proizvoda"])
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
    kat = pronadji_kategoriju(args.kat)
    if not kat:
        print(f"Kategorija '{args.kat}' nije pronađena u config.py")
        sys.exit(1)
    kategorije = [kat]
else:
    kategorije = KATEGORIJE

print("Preuzimam sitemap...")
sitemap_text = preuzmi_sitemap()

ukupno_sacuvano = 0
ukupno_gresaka = 0

for kat_config in kategorije:
    s, g = obradi_kategoriju(sitemap_text, kat_config)
    ukupno_sacuvano += s
    ukupno_gresaka += g

print(f"\nUkupno sačuvano: {ukupno_sacuvano}, greške: {ukupno_gresaka}")
