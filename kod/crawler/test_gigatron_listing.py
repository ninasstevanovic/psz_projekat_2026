import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://gigatron.rs/tv-audio-video/televizori"

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

linkovi = soup.find_all("a", href=True)

proizvod_linkovi = []
for link in linkovi:
    href = link["href"]
    if "/proizvod/" in href:
        pun_link = urljoin(url, href)
        if pun_link not in proizvod_linkovi:
            proizvod_linkovi.append(pun_link)

print(f"Pronađeno ukupno: {len(proizvod_linkovi)} linkova")
print("Prvih 10:")
for l in proizvod_linkovi[:10]:
    print(l)
