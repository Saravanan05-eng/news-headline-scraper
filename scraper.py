import requests
from bs4 import BeautifulSoup

URL = "https://www.hindustantimes.com/latest-news"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}

try:
    response = requests.get(URL, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Find headlines - Hindustan Times uses h3 with class "hdg3"
    headlines = soup.find_all("h3", class_="hdg3")

    titles = [h.get_text(strip=True) for h in headlines if h.get_text(strip=True)]

    with open("headlines.txt", "w", encoding="utf-8") as f:
        for title in titles:
            f.write(title + "\n")

    print(f"✅ Scraped {len(titles)} headlines and saved to 'headlines.txt'.")

except requests.exceptions.RequestException as e:
    print("❌ Error:", e)