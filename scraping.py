import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("Page Title:", soup.title.text)

books = soup.find_all("article", class_="product_pod")

with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Book Name", "Price"])

    print("\nBooks:\n")

    for book in books:
        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        print(name, "-", price)

        writer.writerow([name, price])

print("\nData saved successfully in books.csv")