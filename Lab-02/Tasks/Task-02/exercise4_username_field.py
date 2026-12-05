from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    # 1. Open a login page (HTML: <input type="text" name="username" id="username">)
    driver.get("https://the-internet.herokuapp.com/login")

    # 2/3. Locate the username field using different strategies
    by_id = driver.find_element(By.ID, "username")
    print("Username field found using By.ID")

    by_name = driver.find_element(By.NAME, "username")
    print("Username field found using By.NAME")

    by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
    print("Username field found using By.CSS_SELECTOR")

    by_xpath = driver.find_element(By.XPATH, '//input[@name="username"]')
    print("Username field found using By.XPATH")

    # All strategies should point to the same element
    print("All locators return the same element:",
          by_id == by_name == by_css == by_xpath)
finally:
    # 4. Close the browser
    driver.quit()
