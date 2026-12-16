import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"

print("Connecting to website...")

try:
    response = requests.get(URL, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    book_data = []

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        book_data.append([title, price, availability])

        print("Book:", title)
        print("Price:", price)
        print("Availability:", availability)
        print("-" * 40)

    with open("scraped_books.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Title", "Price", "Availability"])
        writer.writerows(book_data)

    print("\nScraping completed!")
    print("Total books collected:", len(book_data))
    print("Data saved to scraped_books.csv")

except requests.RequestException as error:
    print("Website connection error:", error)

except Exception as error:
    print("An error occurred:", error)