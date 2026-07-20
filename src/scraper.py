import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://www.poemhunter.com"
START_URL = "https://www.poemhunter.com/poems/best-poems/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# -----------------------------
# Get links to the top 100 poems
# -----------------------------
response = requests.get(START_URL, headers=HEADERS)
soup = BeautifulSoup(response.text, "html.parser")

poem_links = []

for a in soup.find_all("a", href=True):
    href = a["href"]

    if href.startswith("/poem/"):
        full = BASE_URL + href

        if full not in poem_links:
            poem_links.append(full)

print(f"{len(poem_links)} poem links found")

# Keep only the first 100 poem links
poem_links = poem_links[:100]

# -----------------------------
# Extract poem information
# -----------------------------
data = []

for i, url in enumerate(poem_links, 1):

    print(f"{i}/100  {url}")

    try:

        r = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(r.text, "html.parser")

        # Extract poem title
        title = soup.find("h1")
        title = title.get_text(strip=True) if title else ""

        # Extract author name
        author = soup.find("h2", class_="phpsTitle")
        author = author.get_text(strip=True) if author else ""

        # Extract poem text
        poem = ""

        div = soup.find("div", class_="phContent")

        if div:
            poem = div.get_text("\n", strip=True)

        data.append({
            "title": title,
            "author": author,
            "poem": poem,
            "url": url
        })

        # Pause for one second between requests
        time.sleep(1)

    except Exception as e:

        print(e)

# -----------------------------
# Save the data as a CSV file
# -----------------------------
df = pd.DataFrame(data)

df.to_csv("poems2.csv", index=False, encoding="utf-8-sig")

print(df.head())

print("Done!")
