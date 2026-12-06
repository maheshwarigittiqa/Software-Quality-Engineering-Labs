
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

driver = webdriver.Chrome()

try:
    # Create output folder if it does not exist
    os.makedirs("output", exist_ok=True)

    # Open Python official website
    driver.get("https://www.python.org")

    driver.maximize_window()

    # Wait until header becomes visible
    wait = WebDriverWait(driver, 15)

    header = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "header")
        )
    )

    # Capture only header screenshot
    header.screenshot("output/header_screenshot.png")

    print("Header screenshot saved successfully.")

finally:
    driver.quit()
