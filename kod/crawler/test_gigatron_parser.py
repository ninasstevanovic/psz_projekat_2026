import requests
from gigatron_parser import parsiraj_proizvod

URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search/category-1/tv-audio-video/category-2/televizori/trade-policy/1?count=24&page=1"

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
response.raise_for_status()

proizvodi = response.json()["products"]

for proizvod in proizvodi[:5]:
    rezultat = parsiraj_proizvod(proizvod, "televizori", "televizor")
    print("=" * 50)
    for kljuc, vrednost in rezultat.items():
        if kljuc == "tehnicke_karakteristike":
            print(f"  {kljuc}: [JSON - {len(vrednost)} znakova]")
        else:
            print(f"  {kljuc}: {vrednost}")
print("=" * 50)
