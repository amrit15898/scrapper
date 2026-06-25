import requests
import csv
from bs4 import BeautifulSoup


# The target url 
url = "https://quotes.toscrape.com/"

# 1. Fetch the web page content 
response = requests.get(url)

# 2. Parse the HTML 
soup = BeautifulSoup(response.text, "html.parser")

# 3. Find and extract all quote blocks 
qutoe_element = soup.find_all("div", class_="quote")

qutoes = []

with open("quotes.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "DOB", "Birth Place"])

    for element in qutoe_element:
        text = element.find("span", class_="text").text
        author = element.find("small", class_="author").text
        about_author_link = element.find("a")["href"]
        print(f"about author linke is {about_author_link}")
        author_page = requests.get(url+about_author_link)
        author_page_data = BeautifulSoup(author_page.text, "html.parser")
        author_dob = author_page_data.find("span", class_="author-born-date").text
        author_birth_pace = author_page_data.find("span", class_="author-born-location").text
        # clean up any weird spacing and write the row 
        writer.writerow([
            text.strip(), 
            author.strip(), 
            author_dob.strip(), 
            author_birth_pace.strip()
            ])


print("Data successfully saved to quotes.csv!")