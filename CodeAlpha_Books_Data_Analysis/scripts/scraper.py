import requests
from bs4 import BeautifulSoup
import pandas as pd
from pathlib import Path

base_dir = Path(__file__).resolve().parents[1]
output_path = base_dir / "data" / "books_raw.csv"

books = []

for page in range(1, 6):
    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print(f"Failed to access {url} (status code: {response.status_code})")
        continue

    print(f"Website accessed successfully: {url}")
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select("article.product_pod"):
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text.strip()
        rating = book.select_one("p.star-rating")["class"][1]
        availability = book.select_one(".availability").text.strip()
        product_url = book.h3.a["href"]

        if not product_url.startswith("http"):
            product_url = "https://books.toscrape.com/catalogue/" + product_url

        books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "URL": product_url,
            "Page": page,
        })

output_path.parent.mkdir(parents=True, exist_ok=True)
df = pd.DataFrame(books)
df.to_csv(output_path, index=False)

print("\nScraping completed!")
print(f"Books collected: {len(df)}")
print(df.head())