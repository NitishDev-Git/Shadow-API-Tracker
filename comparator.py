import json
from urllib.parse import urlparse
from docs_loader import load_documented

CAPTURED_FILE = "captured_apis.json"
OUTPUT_FILE = "shadow_apis.json"

def normalize(url):
    p = urlparse(url)
    return f"{p.scheme}://{p.netloc}{p.path}".rstrip("/")

def main():
    captured = json.load(open(CAPTURED_FILE))
    documented = load_documented()

    captured_norm = {normalize(url) for url in captured}
    documented_norm = {api.rstrip("/") for api in documented}

    shadow = sorted(list(captured_norm - documented_norm))

    with open(OUTPUT_FILE, "w") as f:
        json.dump(shadow, f, indent=2)

if __name__ == "__main__":
    main()
