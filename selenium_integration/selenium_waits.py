from selenium import webdriver
from selenium.webdriver.common.by import By
# Import the tools needed for Explicit Waits
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    url = "https://quotes.toscrape.com/js/"
    driver.get(url)

    # Define a smart wait with a maximum timeout of 10 seconds
    wait = WebDriverWait(driver, 10)

    print("Waiting for quotes to load dynamically...")
    
    # Tell Selenium to pause UNTIL the elements are present on the DOM
    # This replaces time.sleep(2) entirely!
    quote_elements = wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "quote"))
    )

    print(f"Successfully found {len(quote_elements)} quotes using smart waits!")

    for element in quote_elements[:3]:
        text = element.find_element(By.CLASS_NAME, "text").text
        print(f"- {text}")

finally:
    driver.quit()