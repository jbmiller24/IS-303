
import requests
import pandas
from bs4 import BeautifulSoup
from products import Product, Laptop, Tablet, Phone

# Empty list to eventually store products in
all_products = []

def scrape_category(category, url):
    # Start at page 1
    page_num = 1

    # Continue through all available pages
    while True:

        # Create the URL for the current page
        page_url = f"{url}?page={page_num}"

        # Request the website and error out if not available
        response = requests.get(page_url, timeout=10)
        response.raise_for_status()

        # Convert HTML into a BeautifulSoup object
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all the products on the current page
        laptop_list = soup.select(".thumbnail")
        if not laptop_list:
            break

        # Go through each laptop in the list
        for laptop in laptop_list:

            # Find the name
            name = laptop.select_one("a.title").get_text(strip=True)

            # Find the price
            price = float(laptop.select_one("h4.price").get_text(strip=True).replace("$", ""))

            # Find description
            description = laptop.select_one("p.description").get_text(strip=True)

            # Find review count
            review_count = int(laptop.select_one("p.review-count").get_text(" ", strip=True).split()[0])

            # Create a product object
            if category == "Laptop":
                product_catalog = Laptop(name, price, description, review_count)

            elif category == "Tablet":
                product_catalog = Tablet(name, price, description, review_count)

            else:
                product_catalog = Phone(name, price, description, review_count)

            # Add the object to the product list
            all_products.append(product_catalog)

        # Move to the next page
        page_num += 1


# Scrape all three categories
scrape_category("Laptop", "https://webscraper.io/test-sites/e-commerce/static/computers/laptops")

scrape_category("Tablet", "https://webscraper.io/test-sites/e-commerce/static/computers/tablets")

scrape_category("Phone", "https://webscraper.io/test-sites/e-commerce/static/phones/touch")

# Convert each Product object into a dictionary
product_dicts = []

for product in all_products:
    product_dicts.append(product.to_dict())

# Create a Pandas DataFrame
df = pandas.DataFrame(product_dicts)

# Save the DataFrame as a CSV file
df.to_csv("product_catalog.csv", index=False)

print("CSV file successfully created!")

# Display Summary Report
print("\nPRODUCT CATALOG REPORT")
print("Total Products:", len(all_products))
print("Budget Products:", df["Budget"].sum())
print("Popular Products:", df["Popular"].sum())
print("\nProducts by Category:")
print(df["Category"].value_counts())