from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def call_autoload_with_selenium():
    url = "https://grandvibe.store/final.php"

    # Configure Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    # Browser-like user agent
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    # Initialize driver
    driver = webdriver.Chrome(options=chrome_options)

    try:
        # Navigate to the page
        driver.get(url)

        # Wait for page to load
        time.sleep(3)

        # Wait for specific element
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "h1"))
            )
        except:
            pass

        # Get page source
        page_source = driver.page_source
        print(f"Page loaded successfully")
        print(f"Title: {driver.title}")

        # Find and print specific elements
        h1_elements = driver.find_elements(By.TAG_NAME, "h1")
        for element in h1_elements:
            print(f"H1 found: {element.text}")
        time.sleep(100)

        # Take screenshot (optional)
        # driver.save_screenshot("autoload_screenshot.png")
        # print("Screenshot saved as autoload_screenshot.png")

        return page_source

    finally:
        driver.quit()


# Call the function
while True:
    call_autoload_with_selenium()

