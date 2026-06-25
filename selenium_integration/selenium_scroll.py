import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # 1. Open the website 
    url = "https://quotes.toscrape.com/scroll"
    driver.get(url)
    time.sleep(2)

    # 2. Loop to scroll down 3 times 
    for i in range(3):
        print(f"Scrolling down iteration {i+1}")

        # This excutes a small piece of javascript code inside chrome 
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        # CRUCIAL: Wait for 3 for the network to fetch new data 
        # It tells teh window to scroll to the very bottom of the page 
        time.sleep(2)

    # 2. Now that more quotes have loaded , extract them all 
    quote_elements = driver.find_elements(By.CLASS_NAME, "quote")
    print(f"total len of quotes is {len(quote_elements)}")

    for element in quote_elements:
        text = element.find_element(By.CLASS_NAME, "text").text
        print(f"Text is {text}")

finally:
    driver.quit()