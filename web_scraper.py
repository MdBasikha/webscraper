import requests
from bs4 import BeautifulSoup

# Target news website
url = "https://www.bbc.com/news"

# Custom headers to mimic a browser request
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

try:
    # Send GET request to fetch page content
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Raise error for bad status codes

    # Parse HTML content using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all relevant headlines (common tags: h3, h2)
    headline_tags = soup.find_all(["h3", "h2"])

    # Extract text and save to file
    with open("news_headlines.txt", "w", encoding="utf-8") as file:
        for i, tag in enumerate(headline_tags, 1):
            headline = tag.get_text(strip=True)
            if headline:
                file.write(f"{i}. {headline}\n")

    print("✅ Headlines saved to 'news_headlines.txt'.")

except requests.exceptions.RequestException as e:
    print("❌ Request failed:", e)

except Exception as e:
    print("❌ An error occurred:", e)