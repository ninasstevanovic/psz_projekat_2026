import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "crawler"))

import requests
from emmezeta_parser import parsiraj_proizvod
from save_to_db import sacuvaj_proizvod

URL = "https://www.emmezeta.rs/philips-55put7630-10-55-139cm-4k-uhd-led-google-smart-tv-720180.html"

graphql_proizvod = {
    "sku": "720180",
    "name": "Philips 55PUT7630/10 (55\"/139cm) 4K UHD LED Google Smart TV",
    "url_key": "philips-55put7630-10-55-139cm-4k-uhd-led-google-smart-tv-720180",
    "prices": [
        {"label": "", "amount": "53299", "price_type": "simple_regular"},
        {"label": "Klub -29%", "amount": "37999", "price_type": "simple_loyalty"},
    ],
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers)
response.encoding = "utf-8"
response.raise_for_status()

parsed = parsiraj_proizvod(response.text, URL, graphql_proizvod, "televizori", "televizor")

sacuvaj_proizvod(parsed)

print(f"Sačuvan proizvod: {parsed['naziv']}")
