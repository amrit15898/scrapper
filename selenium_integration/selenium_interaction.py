import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # 1. Navigate to login page 
    url = "https://quotes.toscrape.com/login"
    driver.get(url)
    time.sleep(1) # Let the page load 

    # 2. Find the username field and type into it 
    username_input = driver.find_element(By.ID, "username")
    username_input.send_keys("amrit")

    # 3. Find the password field and type password into it 
    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys("amrit@1234")

    print("Filled out login form fields")
    time.sleep(2) # Pause so you can visually see it filled in the browser!
    # 4. Find the login button and click it 
    login_button = driver.find_element(By.CSS_SELECTOR, "input.btn.btn-primary")
    login_button.click()

    print("Clicked the login button ")
    time.sleep(3) 
finally:
    driver.quit()