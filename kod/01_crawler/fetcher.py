import random
import time
import requests
from config import USER_AGENTS, PAUZA_MIN_S, PAUZA_MAX_S, MAX_POKUSAJA, BACKOFF_BAZA_S


class Fetcher:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": random.choice(USER_AGENTS)
        })

    def get_json(self, url, params=None):
        for pokusaj in range(MAX_POKUSAJA):
            try:
                response = self.session.get(url, params=params, timeout=10)
                response.raise_for_status()
                time.sleep(random.uniform(PAUZA_MIN_S, PAUZA_MAX_S))
                return response.json()

            except requests.HTTPError as e:
                status = e.response.status_code
                if status == 429 or status >= 500:
                    wait = BACKOFF_BAZA_S * (2 ** pokusaj)
                    print(f"  HTTP {status}, čekam {wait}s pa ponavljam...")
                    time.sleep(wait)
                else:
                    raise

        raise Exception(f"Nije uspelo posle {MAX_POKUSAJA} pokušaja: {url}")
