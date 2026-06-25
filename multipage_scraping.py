import csv
import requests
import time
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com"

# start with first page relative path
next_page_url = "/page/1/"

# Open the CSV file before starting the loop
with open("multi_quotes.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)   
    writer.writerow(["Quote", "Author"])

    page_count = 1

    # Loop keeps running as long as a next page url exits
    while next_page_url:
        print(f"Scrapign page {page_count}")

        # conbine base url with the current page 
        response = requests.get(base_url+next_page_url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract quotes from the the current page 
        quote_elements = soup.find_all("div", class_="quote")

        for element in quote_elements:
            text = element.find("span", class_="text").text
            author = element.find("small", class_="author").text
            about_author = element.find("a")["href"]
            writer.writerow([text.strip(), author.strip()])
        
        next_button = soup.find("li", class_="next")

        if next_button:
            next_page_url = next_button.find("a")["href"]
            page_count+=1
            time.sleep(1) # Polite scraping rule: wait 1 second between pages
        else:
            next_page_url=None 



