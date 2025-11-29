import json
import requests
import time

SHADOW_FILE = "shadow_apis.json"
OUTPUT_FILE = "shadow_data.json"

def main():
    shadow = json.load(open(SHADOW_FILE))
    results = {}

    for url in shadow:
        try:
            r = requests.get(url, timeout=10)
            try:
                results[url] = r.json()
            except:
                results[url] = r.text
        except Exception as e:
            results[url] = {"error": str(e)}
        time.sleep(0.5)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
