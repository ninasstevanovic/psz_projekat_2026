import re
import json


def izdvoji_broj_iz_teksta(tekst):
    if not tekst:
        return None
    match = re.search(r'\b(\d{2})\s*"', tekst)
    if match:
        return int(match.group(1))
    match = re.search(r'\b(19|22|24|27|32|40|43|48|50|55|58|65|70|75|77|85|98)[A-Z]', tekst)
    if match:
        return int(match.group(1))
    match = re.search(r'\b(19|22|24|27|32|40|43|48|50|55|58|65|70|75|77|85|98)\b', tekst)
    if match:
        return int(match.group(1))
    return None


def nadji_property(proizvod, moguci_nazivi):
    for prop in proizvod.get("properties", []):
        if prop.get("name") in moguci_nazivi:
            vrednosti = prop.get("values", [])
            return vrednosti[0] if vrednosti else None
    return None


def parsiraj_proizvod(proizvod, kategorija, tip_proizvoda):
    cena = proizvod.get("priceRange", {}).get("sellingPrice", {}).get("lowPrice")
    list_price = proizvod.get("priceRange", {}).get("listPrice", {}).get("lowPrice")

    if list_price and cena and list_price > cena:
        akcijska_cena = list_price
    else:
        akcijska_cena = None

    naziv = proizvod.get("productName", "")
    link_rel = proizvod.get("link", "")

    dijagonala_tekst = nadji_property(proizvod, ["Dijagonala ekrana"])
    velicina_ekrana = izdvoji_broj_iz_teksta(dijagonala_tekst) or izdvoji_broj_iz_teksta(naziv)

    return {
        "prodavnica": "gigatron.rs",
        "sifra_proizvoda": proizvod.get("productId"),
        "link_proizvoda": "https://gigatron.rs" + link_rel if link_rel else None,
        "naziv": naziv,
        "brend": proizvod.get("brand"),
        "kategorija": kategorija,
        "tip_proizvoda": tip_proizvoda,
        "cena": cena,
        "akcijska_cena": akcijska_cena,
        "dostupan": cena is not None and cena > 0,
        "energetska_oznaka": nadji_property(proizvod, ["Energetska klasa"]),
        "velicina_ekrana": velicina_ekrana,
        "kapacitet": izdvoji_broj_iz_teksta(nadji_property(proizvod, [
            "Kapacitet", "Kapacitet frizidera", "Kapacitet zamrzivaca", "Kapacitet detalji"
        ])),
        "zapremina": izdvoji_broj_iz_teksta(nadji_property(proizvod, [
            "Zapremina", "Zapremina frizidera", "Zapremina zamrzivaca", "Zapremina bojlera opseg"
        ])),
        "snaga": izdvoji_broj_iz_teksta(nadji_property(proizvod, [
            "Snaga", "Prikljucna snaga"
        ])),
        "tehnicke_karakteristike": json.dumps(proizvod, ensure_ascii=False),
    }
