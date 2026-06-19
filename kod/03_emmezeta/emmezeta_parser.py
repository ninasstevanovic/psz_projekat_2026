import re
import json
from bs4 import BeautifulSoup


def ocisti_tekst(tekst):
    if tekst is None:
        return None
    tekst = tekst.replace("\x00", "").replace("\\u0000", "")
    return tekst.strip()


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


def nadji_karakteristiku(karakteristike, moguci_kljucevi):
    for kljuc in moguci_kljucevi:
        if kljuc in karakteristike and karakteristike[kljuc]:
            return karakteristike[kljuc]
    return None


def _parsiraj_cenu(el):
    if not el:
        return None
    tekst = el.find(class_="base-currency-price")
    if tekst:
        raw = tekst.get_text(strip=True).replace("din.", "").replace(",", "").strip()
        try:
            return float(raw)
        except ValueError:
            return None
    return None


def parsiraj_proizvod(html, url, graphql_proizvod, kategorija, tip_proizvoda):
    soup = BeautifulSoup(html, "html.parser")

    h1 = soup.find("h1")
    naziv = ocisti_tekst(h1.text if h1 else graphql_proizvod.get("name"))

    tehnicke = {}
    specs = soup.find(class_="product-description__specs")
    if specs:
        for li in specs.find_all("li"):
            if "header" in (li.get("class") or []):
                continue
            tekst = li.get_text(separator=" ", strip=True)
            if " : " in tekst:
                kljuc, vrednost = tekst.split(" : ", 1)
                tehnicke[ocisti_tekst(kljuc)] = ocisti_tekst(vrednost)

    brend = ocisti_tekst(nadji_karakteristiku(tehnicke, ["Brend", "Proizvođač"]))
    if not brend and naziv:
        brend = naziv.split()[0]

    cena_el = soup.find(class_="base-price simple_regular")
    cena = _parsiraj_cenu(cena_el)

    akcijska_el = soup.find(class_="base-price simple_loyalty")
    akcijska_cena = _parsiraj_cenu(akcijska_el)

    if cena is None:
        for pr in (graphql_proizvod.get("prices") or []):
            if pr.get("price_type") == "simple_regular":
                try:
                    cena = float(pr["amount"])
                except (ValueError, TypeError):
                    pass
            elif pr.get("price_type") == "simple_loyalty" and akcijska_cena is None:
                try:
                    akcijska_cena = float(pr["amount"])
                except (ValueError, TypeError):
                    pass

    return {
        "prodavnica": "emmezeta.rs",
        "sifra_proizvoda": graphql_proizvod.get("sku"),
        "link_proizvoda": url,
        "naziv": naziv,
        "brend": brend,
        "kategorija": kategorija,
        "tip_proizvoda": tip_proizvoda,
        "cena": cena,
        "akcijska_cena": akcijska_cena,
        "dostupan": cena is not None and cena > 0,
        "energetska_oznaka": nadji_karakteristiku(tehnicke, [
            "Energetski razred EU", "Energetski razred"
        ]),
        "velicina_ekrana": izdvoji_broj_iz_teksta(
            nadji_karakteristiku(tehnicke, ["Dijagonala ekrana"])
        ),
        "kapacitet": izdvoji_broj_iz_teksta(
            nadji_karakteristiku(tehnicke, ["Kapacitet", "Kapacitet (kg)"])
        ),
        "zapremina": izdvoji_broj_iz_teksta(
            nadji_karakteristiku(tehnicke, ["Zapremina", "Ukupna zapremina"])
        ),
        "snaga": izdvoji_broj_iz_teksta(
            nadji_karakteristiku(tehnicke, ["Snaga", "Priključna snaga", "Nazivna snaga"])
        ),
        "tehnicke_karakteristike": json.dumps(
            {ocisti_tekst(k): ocisti_tekst(v) for k, v in tehnicke.items()},
            ensure_ascii=False
        ),
    }


if __name__ == "__main__":
    import requests

    URL = "https://www.emmezeta.rs/philips-55put7630-10-55-139cm-4k-uhd-led-google-smart-tv-720180.html"

    graphql_proizvod = {
        "sku": "720180",
        "name": "Philips 55PUT7630/10 (55\"/139cm) 4K UHD LED Google Smart TV",
        "url_key": "philips-55put7630-10-55-139cm-4k-uhd-led-google-smart-tv-720180",
        "prices": [
            {"label": "", "amount": "53299", "price_type": "simple_regular"},
            {"label": "Klub -29%", "amount": "37999", "price_type": "simple_loyalty"},
        ],
    }

    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"}
    response = requests.get(URL, headers=headers)
    response.encoding = "utf-8"
    response.raise_for_status()

    rezultat = parsiraj_proizvod(response.text, URL, graphql_proizvod, "televizori", "televizor")

    for kljuc, vrednost in rezultat.items():
        if kljuc == "tehnicke_karakteristike":
            print(f"  {kljuc}: [JSON - {len(vrednost)} znakova]")
        else:
            print(f"  {kljuc}: {vrednost}")
