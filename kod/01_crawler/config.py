BASE_URL = "https://gigatron.rs"

API_BASE_URL = "https://gigatron.myvtex.com/_v/api/intelligent-search/product_search"

COUNT_PER_PAGE = 24

KATEGORIJE = [
    {
        "slug": "tv-audio-video/televizori",
        "api_path": "category-1/tv-audio-video/category-2/televizori/trade-policy/1",
        "kategorija": "televizori",
        "tip_proizvoda": "televizor",
    },
    {
        "slug": "bela-tehnika/frizideri",
        "api_path": "category-1/bela-tehnika/category-2/frizideri/trade-policy/1",
        "kategorija": "frizideri",
        "tip_proizvoda": "frizider",
    },
    {
        "slug": "bela-tehnika/ves-masine",
        "api_path": "category-1/bela-tehnika/category-2/ves-masine/trade-policy/1",
        "kategorija": "ves masine",
        "tip_proizvoda": "ves masina",
    },
    {
        "slug": "bela-tehnika/sporeti",
        "api_path": "category-1/bela-tehnika/category-2/sporeti/trade-policy/1",
        "kategorija": "sporeti",
        "tip_proizvoda": "sporet",
    },
    {
        "slug": "bela-tehnika/masine-za-pranje-sudova",
        "api_path": "category-1/bela-tehnika/category-2/masine-za-pranje-sudova/trade-policy/1",
        "kategorija": "masine za sudove",
        "tip_proizvoda": "masina za sudove",
    },
    {
        "slug": "bela-tehnika/klima-uredaji-i-oprema",
        "api_path": "category-1/bela-tehnika/category-2/klima-uredaji-i-oprema/trade-policy/1",
        "kategorija": "klima uredjaji",
        "tip_proizvoda": "klima uredjaj",
    },
    {
        "slug": "bela-tehnika/aspiratori",
        "api_path": "category-1/bela-tehnika/category-2/aspiratori/trade-policy/1",
        "kategorija": "aspiratori",
        "tip_proizvoda": "aspirator",
    },
    {
        "slug": "bela-tehnika/bojleri",
        "api_path": "category-1/bela-tehnika/category-2/bojleri/trade-policy/1",
        "kategorija": "bojleri",
        "tip_proizvoda": "bojler",
    },
    {
        "slug": "bela-tehnika/mikrotalasne-rerne",
        "api_path": "category-1/bela-tehnika/category-2/mikrotalasne-rerne/trade-policy/1",
        "kategorija": "mikrotalasne",
        "tip_proizvoda": "mikrotalasna",
    },
    {
        "slug": "bela-tehnika/zamrzivaci",
        "api_path": "category-1/bela-tehnika/category-2/zamrzivaci/trade-policy/1",
        "kategorija": "zamrzivaci",
        "tip_proizvoda": "zamrzivac",
    },
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
]

PAUZA_MIN_S = 0.5
PAUZA_MAX_S = 1.5

MAX_POKUSAJA = 3
BACKOFF_BAZA_S = 2
