import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 OPR/112.0.0.0 Safari/537.36",
    "Accept-Language": "ru-RU,ru;q=0.9"
}


def get_soup(url: str) -> BeautifulSoup | None:
    try:
        response = requests.get(url, headers=HEADERS, cookies={'lang': 'ru'}, timeout=10)
        if response.status_code == 200:
            return BeautifulSoup(response.text, 'html.parser')
        print(f"Ошибка HTTP {response.status_code} при запросе: {url}")
    except requests.RequestException as e:
        print(f"Ошибка сети при запросе {url}: {e}")
    return None