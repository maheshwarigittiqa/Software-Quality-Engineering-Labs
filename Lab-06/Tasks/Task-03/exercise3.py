
import unittest
import os
from datetime import datetime
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Verify Google page title 
        #failure will detect 
        self.assertIn("WrongTitle", self.driver.title)

        print("Page title test executed.")

    def tearDown(self):

        # Check whether the test failed
        result = self._outcome.result

        failed = any(
            test is self
            for test, error in result.failures + result.errors
        )

        if failed:
            os.makedirs("output", exist_ok=True)

            # Generate timestamp
            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            filename = f"output/failure_{timestamp}.png"

            # Save failure screenshot
            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
