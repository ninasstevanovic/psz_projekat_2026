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


def parsiraj_cenu(tekst):
    if not tekst:
        return None
    raw = tekst.replace("Din", "").replace(".", "").replace(",", ".").strip()
    try:
        vrednost = float(raw)
        return vrednost if vrednost > 0 else None
    except ValueError:
        return None


def parsiraj_proizvod(html, url, kategorija, tip_proizvoda):
    soup = BeautifulSoup(html, "html.parser")

    # naziv
    h1 = soup.find("h1")
    naziv = h1.get_text(strip=True) if h1 else None

    # brend, sifra, dostupnost — ul.list-unstyled koji sadrzi "Brand:"
    brend = None
    sifra = None
    dostupan = None

    for ul in soup.find_all("ul", class_="list-unstyled"):
        if "Brand:" not in ul.get_text():
            continue
        for li in ul.find_all("li"):
            sadrzaj = li.get_text(strip=True)
            if sadrzaj.startswith("Brand:"):
                a = li.find("a")
                brend = a.get_text(strip=True) if a else sadrzaj.replace("Brand:", "").strip()
            elif sadrzaj.startswith("Model:"):
                vrednost = sadrzaj.replace("Model:", "").strip()
                if vrednost:
                    sifra = vrednost
            elif "Dostupnost:" in sadrzaj:
                span = li.find("span")
                tekst_dostupnosti = span.get_text(strip=True) if span else ""
                if "Na lageru" in tekst_dostupnosti:
                    dostupan = True
                elif "Nema" in tekst_dostupnosti:
                    dostupan = False

    # fallback za sifru: zadnji deo URL-a
    if not sifra:
        sifra = url.rstrip("/").split("/")[-1]

    # fallback za brend: prva rec naziva
    if not brend and naziv:
        brend = naziv.split()[0]

    # cena — ul.list-unstyled > li > h2 koji sadrzi Din, ignorisi 0,00
    cena = None
    for ul in soup.find_all("ul", class_="list-unstyled"):
        h2 = ul.find("h2")
        if h2 and "Din" in h2.get_text():
            cena = parsiraj_cenu(h2.get_text(strip=True))
            if cena is not None:
                break

    # tehnicke karakteristike — <table> redovi sa 2 <td>
    tehnicke = {}
    tabela = soup.find("table")
    if tabela:
        for red in tabela.find_all("tr"):
            kolone = [td.get_text(strip=True) for td in red.find_all("td")]
            if len(kolone) == 2 and kolone[0]:
                kljuc = kolone[0].rstrip(":")
                tehnicke[kljuc] = kolone[1]

    # energetska oznaka — izvuci samo slovo A-G
    energetska_sirova = nadji_karakteristiku(tehnicke, [
        "Energetska klasa", "Energetski razred", "Energetska oznaka"
    ])
    energetska_oznaka = None
    if energetska_sirova:
        match = re.match(r'^([A-G][+]*)', energetska_sirova.strip())
        if match:
            energetska_oznaka = match.group(1)

    # velicina ekrana
    dijagonala = nadji_karakteristiku(tehnicke, ["Dijagonala", "Dijagonala ekrana", "Veličina ekrana"])
    velicina_ekrana = izdvoji_broj_iz_teksta(dijagonala) or izdvoji_broj_iz_teksta(naziv)

    # kapacitet
    kapacitet_tekst = nadji_karakteristiku(tehnicke, ["Kapacitet", "Zapremina bubnaja"])
    kapacitet = validiraj_opseg(izdvoji_broj_iz_teksta(kapacitet_tekst), 1, 100)

    # zapremina
    zapremina_tekst = nadji_karakteristiku(tehnicke, [
        "Zapremina", "Ukupna zapremina", "Neto zapremina"
    ])
    zapremina = validiraj_opseg(izdvoji_broj_iz_teksta(zapremina_tekst), 1, 1000)

    # snaga
    snaga_tekst = nadji_karakteristiku(tehnicke, [
        "Snaga", "Priključna snaga", "Nazivna snaga", "Maksimalna snaga"
    ])
    snaga = validiraj_opseg(izdvoji_broj_iz_teksta(snaga_tekst), 1, 10000)

    return {
        "prodavnica": "neptun.rs",
        "sifra_proizvoda": sifra,
        "link_proizvoda": url,
        "naziv": naziv,
        "brend": brend,
        "kategorija": kategorija,
        "tip_proizvoda": tip_proizvoda,
        "cena": cena,
        "akcijska_cena": None,
        "dostupan": dostupan,
        "energetska_oznaka": energetska_oznaka,
        "velicina_ekrana": validiraj_opseg(velicina_ekrana, 10, 120),
        "kapacitet": kapacitet,
        "zapremina": zapremina,
        "snaga": snaga,
        "tehnicke_karakteristike": json.dumps(tehnicke, ensure_ascii=False),
    }


if __name__ == "__main__":
    import requests

    URL = "https://www.neptun.rs/bela-tehnika/frizideri/beko-b1854n-ugradni-frizider-sa-jednim-vratima"
    HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}

    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status()

    rezultat = parsiraj_proizvod(response.text, URL, "frizideri", "frizider")

    for kljuc, vrednost in rezultat.items():
        if kljuc == "tehnicke_karakteristike":
            print(f"  {kljuc}: [JSON - {len(vrednost)} znakova]")
        else:
            print(f"  {kljuc}: {vrednost}")
