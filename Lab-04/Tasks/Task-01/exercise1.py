
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Click Simple Alert button
    driver.find_element(By.ID, "alertButton").click()

    # Wait for alert
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to alert
    alert = driver.switch_to.alert

    # Print alert message
    print("Alert Text:", alert.text)

    # Accept alert
    alert.accept()

    print("Alert accepted successfully.")

    input("Press Enter to close browser...")

finally:
    driver.quit()
