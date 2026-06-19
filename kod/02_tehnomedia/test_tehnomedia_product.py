import requests
from bs4 import BeautifulSoup

URL = "https://www.tehnomedia.rs/tv-video-i-foto-tehnika/televizor/fox-42dtv230e.html#data"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

naziv = soup.find("h1").text.strip()

cena_el = soup.find(class_="added-price")
cena = cena_el.text.strip() if cena_el else None

brend_el = soup.find(class_="product-brand")
brend = brend_el.text.strip() if brend_el else None

dostupnost_el = soup.find(class_="availability")
dostupnost = dostupnost_el.text.strip() if dostupnost_el else None

tabela = soup.find("table")
tehnicke = {}
if tabela:
    for red in tabela.find_all("tr"):
        kolone = [td.get_text(strip=True) for td in red.find_all("td")]
        if len(kolone) == 2:
            tehnicke[kolone[0]] = kolone[1]

print(f"Naziv:      {naziv}")
print(f"Cena:       {cena}")
print(f"Brend:      {brend}")
print(f"Dostupnost: {dostupnost}")
print(f"Tehnicke karakteristike ({len(tehnicke)} stavki):")
for k, v in tehnicke.items():
    print(f"  {k}: {v}")
