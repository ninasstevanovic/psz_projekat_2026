import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import argparse
import requests
import re
import time
from bs4 import BeautifulSoup
from config import KATEGORIJE, HEADERS, PAUZA_SEKUNDI
from neptun_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod


def izvuci_broj_strana(html):
    match = re.search(r'of (\d+) \((\d+) stran', html)
    if match:
        return int(match.group(2))
    return 1


def izvuci_url_ove(html, kat_url):
    soup = BeautifulSoup(html, "html.parser")
    prefiks = kat_url.rstrip("/") + "/"
    videni = set()
    rezultat = []
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith(prefiks) and href != prefiks:
            if href not in videni:
                videni.add(href)
                rezultat.append(href)
    return rezultat


def obradi_kategoriju(kat_config):
    naziv = kat_config["naziv"]
    kat_url = kat_config["url"]
    print(f"\nKategorija: {naziv} ({kat_url})")

    r = requests.get(kat_url, headers=HEADERS, timeout=15)
    r.raise_for_status()
    broj_strana = izvuci_broj_strana(r.text)
    print(f"  Broj strana: {broj_strana}")

    svi_url = []
    for page in range(1, broj_strana + 1):
        url_stranice = f"{kat_url}?page={page}"
        if page == 1:
            html = r.text
        else:
            rp = requests.get(url_stranice, headers=HEADERS, timeout=15)
            rp.raise_for_status()
            html = rp.text
            time.sleep(PAUZA_SEKUNDI)

        url_ovi = izvuci_url_ove(html, kat_url)
        svi_url.extend(url_ovi)

    svi_url = list(dict.fromkeys(svi_url))
    print(f"  Pronađeno URL-ova: {len(svi_url)}")

    sacuvano = 0
    greske = 0

    for i, url in enumerate(svi_url, 1):
        print(f"  [{i}/{len(svi_url)}] {url}")
        try:
            rp = requests.get(url, headers=HEADERS, timeout=15)
            rp.raise_for_status()
            parsed = parsiraj_proizvod(rp.text, url, kat_config["kategorija"], kat_config["tip_proizvoda"])
            sacuvaj_proizvod(parsed)
            sacuvano += 1
        except Exception as e:
            print(f"    GREŠKA: {e}")
            greske += 1

        time.sleep(PAUZA_SEKUNDI)

    print(f"  Sačuvano: {sacuvano}, greške: {greske}")
    return sacuvano, greske


parser = argparse.ArgumentParser()
parser.add_argument("--kat", help="Naziv kategorije (npr. frizideri)")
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
