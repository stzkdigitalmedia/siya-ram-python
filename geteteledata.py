from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def call_autoload_with_selenium():
    url = "https://grandvibe.store/final.php"

    chrome_options = Options()

    # ✅ REQUIRED FOR CHROME 144+
    chrome_options.add_argument("--headless=new")

    # ✅ REQUIRED FOR VPS
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    # ✅ Stable user-agent
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
    )

    # ✅ FORCE system chromedriver
    service = Service("/usr/bin/chromedriver")

    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        driver.get(url)

        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        print("Page loaded successfully")
        print("Title:", driver.title)

        h1_elements = driver.find_elements(By.TAG_NAME, "h1")
        for h1 in h1_elements:
            print("H1:", h1.text)

        # 🔁 KEEP TAB OPEN (LOW LOAD)
        time.sleep(300)  # 5 minutes

    except Exception as e:
        print("ERROR:", e)

    finally:
        driver.quit()


# 🔁 SAFE LOOP (NO CRASH)
while True:
    print("-----------------------started-------------------")
    call_autoload_with_selenium()
    print("-----------------------complted-------------------")
    time.sleep(30)  # wait before restarting browser
