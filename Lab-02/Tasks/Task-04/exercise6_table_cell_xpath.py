from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    # 1. Open a page containing an HTML table
    driver.get("https://www.w3schools.com/html/html_tables.asp")

    # 2/3. XPath for the 2nd <td> inside the 3rd <tr> of the table
    cell = driver.find_element(By.XPATH, '//table[@id="customers"]//tr[3]/td[2]')

    # 4. Print the cell's text
    print("Text of 2nd <td> in 3rd <tr>:", cell.text)
finally:
    # 5. Close the browser
    driver.quit()
