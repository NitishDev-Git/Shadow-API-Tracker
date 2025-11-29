from seleniumwire import webdriver
import json
import time

TARGET_URL = "https://www.myntra.com"
OUTPUT_FILE = "wire_captured_data.json"

def main():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    driver.get(TARGET_URL)
    time.sleep(10)

    collected = []

    for request in driver.requests:
        if request.response:
            url = request.url
            content_type = request.response.headers.get("Content-Type", "")
            print("Captured:", url)

            if ("json" in content_type) or ("application" in content_type):
                try:
                    body = request.response.body.decode("utf-8", errors="ignore")
                except:
                    body = str(request.response.body)

                collected.append({
                    "url": url,
                    "status": request.response.status_code,
                    "headers": dict(request.response.headers),
                    "body": body
                })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(collected, f, indent=2)

    print(f"Saved {len(collected)} API responses into {OUTPUT_FILE}")
    driver.quit()

if __name__ == "__main__":
    main()
