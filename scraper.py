import json, time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

CHROMEDRIVER_PATH = r"C:\Users\Nitish\OneDrive\Desktop\Shadow-Api-Tracker\chromedriver.exe"
TARGET_URL = "https://jsonplaceholder.typicode.com/"
OUTPUT_FILE = "captured_apis.json"

def setup_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
    service = Service(CHROMEDRIVER_PATH)
    return webdriver.Chrome(service=service, options=options)

def extract_urls(logs):
    urls = set()
    for entry in logs:
        try:
            msg = json.loads(entry["message"])["message"]
            if msg["method"] == "Network.requestWillBeSent":
                url = msg["params"]["request"]["url"]
                if url.startswith("http"):
                    urls.add(url)
            if msg["method"] == "Network.responseReceived":
                if msg["params"]["type"] in ("XHR", "Fetch"):
                    url = msg["params"]["response"]["url"]
                    if url.startswith("http"):
                        urls.add(url)
        except:
            continue
    return sorted(urls)

def main():
    driver = setup_driver()
    driver.get(TARGET_URL)
    time.sleep(3)
    logs = driver.get_log("performance")
    urls = extract_urls(logs)
    with open(OUTPUT_FILE, "w") as f:
        json.dump(urls, f, indent=2)
    driver.quit()

if __name__ == "__main__":
    main()
