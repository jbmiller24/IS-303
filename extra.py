# Start at page 1
page_num = 1

# Continue through all available pages
while True:

    # Create the URL for the current page
    url = f"https://webscraper.io/test-sites/e-commerce/static/computers/laptops?page={page_num}"

    # Request the website and error out if not available
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Convert HTML into a BeautifulSoup object
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all the laptop rows on the current page
    laptop_list = soup.select(".page-header")
    if laptop_list != "Laptop":
        break
    
    # Go through each laptop in the list
    for laptop in laptop_list:
            
        # Find the name
        name = laptop.select_one("span.name").get_text(strip=True)
    
        # Find the price
        price = int(laptop.select_one("span.price").get_text(strip=True))
    
        # Find description
        description = int(laptop.select_one("description.card-text").get_text(strip=True))
    
        # Find review count
        review_count = int(laptop.select_one("span.reviewCount").get_text(strip=True))
    
        # Find category 
        category = laptop.select_one("td.ot-losses").get_text(strip=True)

       
        # Create a laptop object
        laptop_catalog = Product(
            name, price, description, review_count, category
        )

         # Add the object to the product list
        all_products.append(laptop_catalog)

    # Move to the next page
    page_num += 1

    Scraping Laptops... 117 products found
Scraping Tablets... 21 products found
Scraping Phones... 9 products found
Total products collected: 147
Budget Products
Laptops (under $500): 38 of 117
Tablets (under $150): 12 of 21
Phones (under $100): 3 of 9
Popular products (10+ reviews): 45
Average Price by Category
Laptop: $909.39
Tablet: $232.04
Phone: $400.66
Most expensive: Asus ROG Strix SCAR Edition GL503VM-ED115T (Laptop) $1,799.00
Least expensive: Nokia 123 (Phone) $24.99
Saved 147 products to product_catalog.csv

def scrape_category(tablet):
    # Start at page 1
    page_num = 1

    # Continue through all available pages
    while True:

        # Create the URL for the current page
        url = f"https://webscraper.io/test-sites/e-commerce/static/computers/tablets?page={page_num}"

        # Request the website and error out if not available
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Convert HTML into a BeautifulSoup object
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all the laptop rows on the current page
        tablet_list = soup.select(".thumbnail")
        if not tablet_list:
            break
        
        # Go through each tablet in the list
        for tablet in tablet_list:
                
            # Find the name
            name = tablet.select_one(".title").get_text(strip=True)
        
            # Find the price
            price = float(tablet.select_one(".price").get_text(strip=True))
        
            # Find description
            description = (tablet.select_one(".description").get_text(strip=True))
        
            # Find review count
            review_count = int(tablet.select_one(".reviews").get_text(strip=True))
        
            # Find category 
            category = tablet.select_one(".category").get_text(strip=True)

           
            # Create a tablet object
            tablet_catalog = Product(
                name, price, description, review_count, category
            )

             # Add the object to the product list
            all_products.append(tablet_catalog)

        # Move to the next page
        page_num += 1

def scrape_category(phone):
    # Start at page 1
    page_num = 1

    # Continue through all available pages
    while True:

        # Create the URL for the current page
        url = f"https://webscraper.io/test-sites/e-commerce/static/phones/touch?page={page_num}"

        # Request the website and error out if not available
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Convert HTML into a BeautifulSoup object
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all the laptop rows on the current page
        phone_list = soup.select(".thumbnail")
        if not phone_list:
            break
        
        # Go through each phone in the list
        for phone in phone_list:
                
            # Find the name
            name = phone.select_one(".title").get_text(strip=True)
        
            # Find the price
            price = float(phone.select_one(".price").get_text(strip=True))
        
            # Find description
            description = (phone.select_one(".description").get_text(strip=True))
        
            # Find review count
            review_count = int(phone.select_one(".reviews").get_text(strip=True))
        
            # Find category 
            category = phone.select_one(".category").get_text(strip=True)

           
            # Create a phone object
            phone_catalog = Product(
                name, price, description, review_count, category
            )

             # Add the object to the product list
            all_products.append(phone_catalog)

        # Move to the next page
        page_num += 1