import math
import requests
from config import GRAPHQL_URL, HEADERS, PAGE_SIZE

QUERY_SEARCH = """
{{
  products(search: "{search}" pageSize: {page_size} currentPage: {page}) {{
    total_count
    items {{
      name
      sku
      url_key
      prices {{
        label
        amount
        price_type
      }}
    }}
  }}
}}
"""

QUERY_FILTER = """
{{
  products(filter: {{ category_id: {{ eq: "{category_id}" }} }} pageSize: {page_size} currentPage: {page}) {{
    total_count
    items {{
      name
      sku
      url_key
      prices {{
        label
        amount
        price_type
      }}
    }}
  }}
}}
"""


def dohvati_stranicu(search, page):
    query = QUERY_SEARCH.format(search=search, page_size=PAGE_SIZE, page=page)
    response = requests.post(GRAPHQL_URL, json={"query": query}, headers=HEADERS)
    response.raise_for_status()
    return response.json()


def dohvati_stranicu_category(category_id, page):
    query = QUERY_FILTER.format(category_id=category_id, page_size=PAGE_SIZE, page=page)
    response = requests.post(GRAPHQL_URL, json={"query": query}, headers=HEADERS)
    response.raise_for_status()
    return response.json()


def izvuci_proizvode(response_json):
    try:
        return response_json["data"]["products"]["items"] or []
    except (KeyError, TypeError):
        return []


def ukupan_broj_proizvoda(response_json):
    try:
        return response_json["data"]["products"]["total_count"] or 0
    except (KeyError, TypeError):
        return 0


def _dohvati_sve_stranice(prva_stranica_fn, *args):
    prva = prva_stranica_fn(*args, 1)
    ukupno = ukupan_broj_proizvoda(prva)
    broj_strana = math.ceil(ukupno / PAGE_SIZE) if ukupno else 0

    svi = list(izvuci_proizvode(prva))
    for page in range(2, broj_strana + 1):
        odgovor = prva_stranica_fn(*args, page)
        svi.extend(izvuci_proizvode(odgovor))

    return svi, ukupno


def dohvati_sve_proizvode(kat_config):
    search_proizvodi, search_ukupno = _dohvati_sve_stranice(
        lambda s, p: dohvati_stranicu(s, p),
        kat_config["search"]
    )

    filter_proizvodi, filter_ukupno = _dohvati_sve_stranice(
        lambda cid, p: dohvati_stranicu_category(cid, p),
        kat_config["category_id"]
    )

    videni = set()
    rezultat = []
    for p in search_proizvodi + filter_proizvodi:
        kljuc = p.get("url_key") or p.get("sku")
        if kljuc and kljuc not in videni:
            videni.add(kljuc)
            rezultat.append(p)

    return rezultat, search_ukupno, filter_ukupno


if __name__ == "__main__":
    from config import KATEGORIJE

    kat = next(k for k in KATEGORIJE if k["naziv"] == "televizori")

    print(f"Kategorija: {kat['naziv']}")
    print("Dohvatam proizvode (search + category_id)...")

    svi, search_ukupno, filter_ukupno = dohvati_sve_proizvode(kat)

    print(f"  Search proizvoda:    {search_ukupno}")
    print(f"  Category proizvoda:  {filter_ukupno}")
    print(f"  Nakon unije:         {len(svi)}")
