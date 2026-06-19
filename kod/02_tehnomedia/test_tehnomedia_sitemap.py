import requests
import re

SITEMAP_URL = "https://www.tehnomedia.rs/get/sitemap_proizvodi.php"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

response = requests.get(SITEMAP_URL, headers=headers)
response.raise_for_status()

svi_url = re.findall(r"<loc>(https://www\.tehnomedia\.rs/[^<]+)</loc>", response.text)

televizori = [url for url in svi_url if "/televizor/" in url]

print(f"Pronađeno URL-ova za televizore: {len(televizori)}")
print()
print("Prvih 10:")
for url in televizori[:10]:
    print(" ", url)
