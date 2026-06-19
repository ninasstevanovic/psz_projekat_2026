import requests
import re
from bs4 import BeautifulSoup

URL = "https://www.neptun.rs/bela-tehnika/frizideri/beko-b1854n-ugradni-frizider-sa-jednim-vratima"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=HEADERS)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")

# naziv - <h1>
naziv_el = soup.find("h1")
naziv = naziv_el.get_text(strip=True) if naziv_el else None

# brend, model, dostupnost - ul.list-unstyled koji sadrzi "Brand:"
brend = None
sifra = None
dostupan = None
for ul in soup.find_all("ul", class_="list-unstyled"):
    tekst = ul.get_text()
    if "Brand:" not in tekst:
        continue
    for li in ul.find_all("li"):
        sadrzaj = li.get_text(strip=True)
        if sadrzaj.startswith("Brand:"):
            a = li.find("a")
            brend = a.get_text(strip=True) if a else sadrzaj.replace("Brand:", "").strip()
        elif sadrzaj.startswith("Model:"):
            sifra = sadrzaj.replace("Model:", "").strip()
        elif "Dostupnost:" in sadrzaj:
            span = li.find("span")
            dostupan = span.get_text(strip=True) if span else None

# cena - ul.list-unstyled koji sadrzi "Din" u h2
cena = None
for ul in soup.find_all("ul", class_="list-unstyled"):
    h2 = ul.find("h2")
    if h2 and "Din" in h2.get_text():
        raw = h2.get_text(strip=True).replace("Din", "").replace(".", "").replace(",", ".").strip()
        try:
            cena = float(raw)
        except ValueError:
            pass
        break

# tehnicke karakteristike - <table> sa redovima kljuc/vrednost
tehnicke = {}
tabela = soup.find("table")
if tabela:
    for red in tabela.find_all("tr"):
        kolone = [td.get_text(strip=True) for td in red.find_all("td")]
        if len(kolone) == 2 and kolone[0]:
            tehnicke[kolone[0].rstrip(":")] = kolone[1]

# energetska oznaka - iz tehnickih karakteristika
energetska_oznaka = tehnicke.get("Energetska klasa")

# ispis rezultata
print(f"naziv:             {naziv}")
print(f"brend:             {brend}")
print(f"sifra (model):     {sifra}")
print(f"cena:              {cena}")
print(f"akcijska_cena:     None (nema na ovom proizvodu)")
print(f"dostupan:          {dostupan}")
print(f"energetska_oznaka: {energetska_oznaka}")
print(f"tehnicke (kljucevi): {list(tehnicke.keys())}")
