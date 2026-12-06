
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    # Maximize browser window
    driver.maximize_window()

    # Website 1: Wikipedia
    driver.get("https://www.wikipedia.org")
    time.sleep(2)

    driver.save_screenshot("output/wikipedia_screenshot.png")
    print("Wikipedia screenshot saved.")

    # Website 2: Google
    driver.get("https://www.google.com")
    time.sleep(2)

    driver.save_screenshot("output/google_screenshot.png")
    print("Google screenshot saved.")

    # Website 3: Python
    driver.get("https://www.python.org")
    time.sleep(2)

    driver.save_screenshot("output/python_screenshot.png")
    print("Python screenshot saved.")

    # Get screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 characters:", len(screenshot_b64))

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()
