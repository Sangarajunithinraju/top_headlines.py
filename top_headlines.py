import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def fetch_headlines(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # raises error for 4xx/5xx
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    tags = soup.find_all("h2")

    headlines = []
    for tag in tags:
        text = tag.get_text(strip=True)
        if text and text not in headlines:  # skip empty and duplicates
            headlines.append(text)
    return headlines


def save_headlines(headlines, filename="headlines.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for i, title in enumerate(headlines, start=1):
            f.write(f"{i}. {title}\n")


if __name__ == "__main__":
    headlines = fetch_headlines(URL)
    if headlines:
        save_headlines(headlines)
        print(f"Saved {len(headlines)} headlines to headlines.txt")
    else:
        print("No headlines found.")