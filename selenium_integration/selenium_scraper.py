import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Initalize the automated Chrome browser
driver = webdriver.Chrome()

try:
    # 2. Tell the browser to open a webpage
    url = "https://quotes.toscrape.com/js/"
    driver.get(url)

    # 3. Pause for a brief second to let the javascript finish running 
    time.sleep(2)

    # 4. Find element using 'selenium' built-in methods 
    # this is equivalent of soup.find_all
    quote_elements = driver.find_elements(By.CLASS_NAME, "quote")

    for element in quote_elements:
        text = element.find_element(By.CLASS_NAME, "text").text
        author = element.find_element(By.CLASS_NAME, "author").text

        print(f"text - {text} and author is {author}")
finally:
    driver.quit()