import re
import json
from bs4 import BeautifulSoup


def izdvoji_broj_iz_teksta(tekst):
    if not tekst:
        return None
    match = re.search(r'\b(\d{2})\s*"', tekst)
    if match:
        return int(match.group(1))
    match = re.search(r'\b(19|22|24|27|32|40|43|48|50|55|58|65|70|75|77|85|98)[A-Z]', tekst)
    if match:
        return int(match.group(1))
    match = re.search(r'\b(\d+)\s*(?:kg|l|W|kW)\b', tekst)
    if match:
        return int(match.group(1))
    match = re.search(r'\b(19|22|24|27|32|40|43|48|50|55|58|65|70|75|77|85|98)\b', tekst)
    if match:
        return int(match.group(1))
    return None


def validiraj_opseg(vrednost, minimum, maksimum):
    if vrednost is None:
        return None
    if minimum <= vrednost <= maksimum:
        return vrednost
    return None


def nadji_karakteristiku(karakteristike, moguci_kljucevi):
    for kljuc in moguci_kljucevi:
        if kljuc in karakteristike and karakteristike[kljuc]:
            return karakteristike[kljuc]
    return None


def parsiraj_proizvod(html, url, kategorija, tip_proizvoda):
    soup = BeautifulSoup(html, "html.parser")

    naziv_el = soup.find("h1")
    naziv = naziv_el.text.strip() if naziv_el else None

    brend_el = soup.find(class_="product-brand")
    brend = brend_el.text.strip() if brend_el else None

    cena_el = soup.find(class_="added-price")
    cena = None
    if cena_el:
        cena_tekst = cena_el.text.strip().replace(".", "").replace(",", ".")
        try:
            cena = float(cena_tekst)
        except ValueError:
            cena = None

    sifra = url.split("/")[-1].replace(".html", "").replace("#data", "")

    tehnicke = {}
    tabela = soup.find("table")
    if tabela:
        for red in tabela.find_all("tr"):
            kolone = [td.get_text(strip=True) for td in red.find_all("td")]
            if len(kolone) == 2 and kolone[0]:
                tehnicke[kolone[0]] = kolone[1]

    energetska_oznaka = nadji_karakteristiku(tehnicke, [
        "Energijska klasa", "Energetska klasa", "Energetski razred"
    ])

    dijagonala_tekst = nadji_karakteristiku(tehnicke, [
        "Diagonala ekrana", "Dijagonala ekrana", "Veličina ekrana"
    ])
    velicina_ekrana = izdvoji_broj_iz_teksta(dijagonala_tekst) or izdvoji_broj_iz_teksta(naziv)

    kapacitet = izdvoji_broj_iz_teksta(nadji_karakteristiku(tehnicke, [
        "Kapacitet", "Kapacitet bubnaja", "Zapremina bubnaja"
    ]))

    zapremina = izdvoji_broj_iz_teksta(nadji_karakteristiku(tehnicke, [
        "Zapremina", "Neto zapremina", "Ukupna zapremina"
    ]))

    snaga = izdvoji_broj_iz_teksta(nadji_karakteristiku(tehnicke, [
        "Snaga", "Nazivna snaga", "Priključna snaga", "Maksimalna snaga"
    ]))

    return {
        "prodavnica": "tehnomedia.rs",
        "sifra_proizvoda": sifra,
        "link_proizvoda": url.replace("#data", ""),
        "naziv": naziv,
        "brend": brend,
        "kategorija": kategorija,
        "tip_proizvoda": tip_proizvoda,
        "cena": cena,
        "akcijska_cena": None,
        "dostupan": None,
        "energetska_oznaka": energetska_oznaka,
        "velicina_ekrana": validiraj_opseg(velicina_ekrana, 10, 120),
        "kapacitet": validiraj_opseg(kapacitet, 1, 100),
        "zapremina": validiraj_opseg(zapremina, 1, 1000),
        "snaga": validiraj_opseg(snaga, 1, 10000),
        "tehnicke_karakteristike": json.dumps(tehnicke, ensure_ascii=False),
    }


if __name__ == "__main__":
    import requests

    URL = "https://www.tehnomedia.rs/tv-video-i-foto-tehnika/televizor/fox-42dtv230e.html#data"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"}

    response = requests.get(URL, headers=headers)
    response.raise_for_status()

    rezultat = parsiraj_proizvod(response.text, URL, "televizori", "televizor")

    for kljuc, vrednost in rezultat.items():
        if kljuc == "tehnicke_karakteristike":
            print(f"  {kljuc}: [JSON - {len(vrednost)} znakova]")
        else:
            print(f"  {kljuc}: {vrednost}")
