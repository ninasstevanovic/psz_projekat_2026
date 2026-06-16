from fetcher import Fetcher
from config import API_BASE_URL, COUNT_PER_PAGE

fetcher = Fetcher()


def dohvati_stranicu(kategorija_config, page):
    url = f"{API_BASE_URL}/{kategorija_config['api_path']}"
    params = {
        "an": "gigatron",
        "count": COUNT_PER_PAGE,
        "hide-unavailable-items": "true",
        "operator": "and",
        "fuzzy": "0",
        "page": page,
    }
    return fetcher.get_json(url, params=params)


def izvuci_proizvode(odgovor):
    return odgovor.get("products", [])


def ukupan_broj_proizvoda(odgovor):
    return odgovor.get("recordsFiltered")
