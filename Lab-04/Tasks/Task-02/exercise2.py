
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Click Confirm Dialog button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Print confirmation message
    print("Confirm Text:", confirm.text)

    # Click Cancel button
    confirm.dismiss()

    # Get result from webpage
    result = driver.find_element(By.ID, "confirmResult").text

    print("Confirm Result:", result)

    input("Press Enter to close browser...")

finally:
    driver.quit()
