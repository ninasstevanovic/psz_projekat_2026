import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

import argparse
import time
from config import KATEGORIJE, COUNT_PER_PAGE
from gigatron_api import dohvati_stranicu, izvuci_proizvode, ukupan_broj_proizvoda

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))
from gigatron_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod


def obradi_kategoriju(kat_config):
    print(f"\nKategorija: {kat_config['kategorija']}")

    prva = dohvati_stranicu(kat_config, page=1)
    ukupno = ukupan_broj_proizvoda(prva)
    ukupno_stranica = -(-ukupno // COUNT_PER_PAGE)
    print(f"Ukupno proizvoda: {ukupno}, stranica: {ukupno_stranica}")

    sacuvano = 0

    for page in range(1, ukupno_stranica + 1):
        print(f"  Stranica {page}/{ukupno_stranica}...")

        if page == 1:
            data = prva
        else:
            data = dohvati_stranicu(kat_config, page=page)

        for proizvod in izvuci_proizvode(data):
            parsed = parsiraj_proizvod(proizvod, kat_config["kategorija"], kat_config["tip_proizvoda"])
            sacuvaj_proizvod(parsed)
            sacuvano += 1

        if page < ukupno_stranica:
            time.sleep(1)

    print(f"  Sačuvano: {sacuvano}")
    return sacuvano


parser = argparse.ArgumentParser()
parser.add_argument("--kat", help="Naziv jedne kategorije (npr. televizori)")
args = parser.parse_args()

if args.kat:
    kategorije = [k for k in KATEGORIJE if k["kategorija"] == args.kat]
    if not kategorije:
        print(f"Kategorija '{args.kat}' nije pronađena u config.py")
        sys.exit(1)
else:
    kategorije = KATEGORIJE

ukupno_sacuvano = 0
for kat in kategorije:
    ukupno_sacuvano += obradi_kategoriju(kat)

print(f"\nUkupno sačuvano: {ukupno_sacuvano}")
