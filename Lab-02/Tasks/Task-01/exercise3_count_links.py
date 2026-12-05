from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    # 1. Open the Wikipedia homepage
    driver.get("https://www.wikipedia.org/")

    # 2. Locate all anchor elements by tag name
    links = driver.find_elements(By.TAG_NAME, "a")

    # 3. Print the total number of links
    print("Total links found on Wikipedia homepage:", len(links))
finally:
    # 4. Close the browser
    driver.quit()
