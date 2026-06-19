import requests

URL = "https://www.emmezeta.rs/graphql"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
}

query = """
{
  products(search: "televizor" pageSize: 5 currentPage: 1) {
    total_count
    items {
      name
      sku
      url_key
      prices {
        label
        amount
        price_type
      }
      storefront_attributes {
        declarationAttributes { label value }
        otherAttributes { label value }
      }
    }
  }
}
"""

response = requests.post(URL, json={"query": query}, headers=headers)
response.raise_for_status()

data = response.json()
proizvodi = data["data"]["products"]

print(f"Ukupno proizvoda: {proizvodi['total_count']}")
print()

for p in proizvodi["items"]:
    cena = None
    for pr in (p.get("prices") or []):
        if pr.get("price_type") == "simple_regular":
            cena = pr.get("amount")
            break

    attrs = p.get("storefront_attributes") or {}
    broj_atributa = sum(
        len(attrs.get(grupa) or [])
        for grupa in ["declarationAttributes", "otherAttributes"]
    )

    print(f"Naziv:          {p['name']}")
    print(f"SKU:            {p['sku']}")
    print(f"URL key:        {p['url_key']}")
    print(f"Cena:           {cena}")
    print(f"Broj atributa:  {broj_atributa}")
    print()
