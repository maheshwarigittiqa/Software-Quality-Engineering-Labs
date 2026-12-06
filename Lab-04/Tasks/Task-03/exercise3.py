
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Click Prompt Dialog button
    driver.find_element(By.ID, "promtButton").click()

    # Wait for prompt dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to prompt dialog
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt Text:", prompt.text)

    # Enter student name
    prompt.send_keys("Gittiqa Kumari")

    # Click OK
    prompt.accept()

    # Get response from webpage
    result = driver.find_element(By.ID, "promptResult").text

    print("Prompt Response:", result)

    input("Press Enter to close browser...")

finally:
    driver.quit()
