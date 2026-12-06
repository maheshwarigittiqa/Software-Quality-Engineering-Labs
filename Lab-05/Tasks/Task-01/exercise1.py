
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # Apply 10 seconds implicit wait
    driver.implicitly_wait(10)

    # Open DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate button after waiting
    btn = driver.find_element(By.ID, "enableAfter")

    # Print button text
    print("Button Text:", btn.text)

finally:
    driver.quit()
