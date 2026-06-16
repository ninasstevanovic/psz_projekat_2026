import requests

URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search/category-1/tv-audio-video/category-2/televizori/trade-policy/1?count=24&page=1"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

data = response.json()

ukupno = data.get("recordsFiltered")
print(f"Ukupan broj proizvoda u kategoriji: {ukupno}")

proizvodi = data["products"]
print(f"Vraćeno na ovoj stranici: {len(proizvodi)}")
print()

for p in proizvodi[:5]:
    naziv = p["productName"]
    cena = p["priceRange"]["sellingPrice"]["lowPrice"]
    link = "https://gigatron.rs" + p["link"]

    print(f"Naziv: {naziv}")
    print(f"Cena:  {cena}")
    print(f"Link:  {link}")
    print()
