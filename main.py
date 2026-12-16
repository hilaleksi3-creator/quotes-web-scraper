"""Collect quotes, authors and tags from the Quotes to Scrape practice site."""

from pathlib import Path
import time

import requests
from bs4 import BeautifulSoup
import pandas as pd


def main():
    # Butun sayfalardan gelen bilgiler ayni listede birikir.
    data = []

    # range son sayiyi dahil etmez: 1, 2, ... 10.
    for page in range(1, 11):
        url = f"https://quotes.toscrape.com/page/{page}/"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")

        # Beklenmeyen bos bir sayfayi basarili saymayalim.
        if not quotes:
            raise ValueError(f"{page}. sayfada soz bulunamadi: {url}")

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)

            tags = quote.find_all("a", class_="tag")
            tag_names = []
            for tag in tags:
                tag_names.append(tag.get_text(strip=True))

            tags_text = ", ".join(tag_names)

            data.append({
                "Author": author,
                "Quote": text,
                "Tags": tags_text,
            })

        print(f"{page}. sayfa tamamlandi: {len(quotes)} soz")

        # Sayfalar arasinda kisa bir ara ver.
        if page < 10:
            time.sleep(1)

    df = pd.DataFrame(data)

    # Dosyalari terminalin konumundan bagimsiz olarak main.py yanina kaydet.
    project_dir = Path(__file__).resolve().parent
    excel_path = project_dir / "all_quotes.xlsx"
    csv_path = project_dir / "all_quotes.csv"

    df.to_excel(excel_path, index=False)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    print(f"Toplam kayit: {len(df)}")
    print(f"Tekrar eden soz: {df.duplicated(subset=['Quote']).sum()}")
    print(f"Excel: {excel_path}")
    print(f"CSV: {csv_path}")


if __name__ == "__main__":
    main()
