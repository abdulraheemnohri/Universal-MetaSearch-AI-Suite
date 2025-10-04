from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_driver():
    """Initializes and returns a headless Chrome WebDriver."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def perform_search(driver, url: str):
    """
    Navigates to a URL and extracts the page title and a snippet of the body.
    """
    try:
        driver.get(url)
        # Wait for the body tag to be present, as a simple measure of page load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        title = driver.title
        body_element = driver.find_element(By.TAG_NAME, "body")
        snippet = body_element.text[:500] # Get the first 500 characters of the body text

        return {
            "title": title,
            "url": url,
            "snippet": snippet
        }
    except Exception as e:
        print(f"An error occurred while searching {url}: {e}")
        return {
            "title": "Error",
            "url": url,
            "snippet": str(e)
        }