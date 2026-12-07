import requests
import pandas
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class Book:
    def __init__ (
        self, 
        title,
        price,
        availability,
        url
    ):

        self.title = title
        self.price = price
        self.availability = availability
        self.url = url

# Request the site and error out if not available
home_url = "https://books.toscrape.com/index.html"
response = requests.get(home_url, timeout=10)
response.raise_for_status()

# Convert the HTML into a searchable BeautifulSoup object
soup = BeautifulSoup(response.text, "html.parser")

#Empty list to eventually store books in
books = []

while
    # Find all the books on the current page
    book_cards = soup.select("article.product_pod")

    # Go through each card in the list
    for card in book_cards:

        # Find the title
        title_link = card.select_one("h3 a")
        title = title_link["title"]

        # Find price
        price_text = card.select_one("p.price_color").get_text(strip=True)
        price = float(price_text.replace("Â£", ""))

        # Find availability
        availability = card.select_one("p.instock.availability").get_text(" ", strip=True)

        book_url = urljoin(home_url, title_link["href"])

        book = Book(
            title,
            price,
            availability,
            book_url,
        )

        books.append(book)

# Dictionary vs Class, Dictionary can hold stuff--it's a repository, a class can do things like methods
#Objects: - Reusable behavior, validation, methods, consistent structure, inheritance, different kids of related objects
#Dictionaries: - simple data storage, JSON-style data, data transfer, panda rows, csv export