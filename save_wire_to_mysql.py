import mysql.connector
import json
import os

JSON_FILE = "wire_captured_data.json"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Nit@19040108",
    "database": "shadow_api_db",
    "charset": "utf8mb4"
}

def load_json(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_to_mysql(records):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    insert_sql = """
        INSERT INTO wire_api_data (url, status, headers, body)
        VALUES (%s, %s, %s, %s)
    """
    for rec in records:
        url = rec.get("url", "")
        status = rec.get("status", None) or (rec.get("status_code") if rec.get("status_code") else None)
        headers = rec.get("headers", {})
        body = rec.get("body", "")

        headers_text = json.dumps(headers, ensure_ascii=False)
        body_text = json.dumps(body, ensure_ascii=False) if isinstance(body, (dict, list)) else str(body)

        cursor.execute(insert_sql, (url, status, headers_text, body_text))

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Inserted {len(records)} rows into wire_api_data")

def main():
    records = load_json(JSON_FILE)
    if not records:
        print("No records to insert.")
        return
    save_to_mysql(records)

if __name__ == "__main__":
    main()
