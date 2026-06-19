import requests
import re
from config import SITEMAP_URL, HEADERS, KATEGORIJE


def preuzmi_sitemap():
    response = requests.get(SITEMAP_URL, headers=HEADERS)
    response.raise_for_status()
    return response.text


def izdvoji_url_ove_za_kategoriju(sitemap_text, kategorija_config):
    svi_url = re.findall(r"<loc>(https://www\.tehnomedia\.rs/[^<]+)</loc>", sitemap_text)
    paterni = kategorija_config["sitemap_paterni"]

    videni = set()
    rezultat = []
    for url in svi_url:
        if any(p in url for p in paterni) and url not in videni:
            videni.add(url)
            rezultat.append(url)

    return rezultat


def pronadji_kategoriju(naziv):
    for kat in KATEGORIJE:
        if kat["naziv"] == naziv:
            return kat
    return None


if __name__ == "__main__":
    print("Preuzimam sitemap...")
    sitemap_text = preuzmi_sitemap()

    for kat in KATEGORIJE:
        url_ovi = izdvoji_url_ove_za_kategoriju(sitemap_text, kat)
        print(f"{kat['naziv']:<20} -> {len(url_ovi)} URL-ova")
