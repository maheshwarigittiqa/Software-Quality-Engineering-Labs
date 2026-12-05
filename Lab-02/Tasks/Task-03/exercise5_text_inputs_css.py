from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    # 1. Open a page that contains a form
    driver.get("https://www.w3schools.com/html/html_forms.asp")

    # 2. Find all input elements of type 'text' using a CSS selector
    text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

    # 3. Print the number of matching elements
    print("Number of text inputs found:", len(text_inputs))

    # 4. Print an identifying attribute for each element
    for i, inp in enumerate(text_inputs, start=1):
        print(f"Input {i}: id = {inp.get_attribute('id')}, "
              f"name = {inp.get_attribute('name')}")
finally:
    # 5. Close the browser
    driver.quit()
