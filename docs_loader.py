import json

def load_documented(path="documented_apis.json"):
    with open(path, "r") as f:
        apis = json.load(f)
    return set(api.rstrip("/") for api in apis)

if __name__ == "__main__":
    print(load_documented())

