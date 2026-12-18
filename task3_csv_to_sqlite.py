import csv
from pathlib import Path
import sqlite3

# ASSUMPTIONS:
# 1. Input CSV is UTF-8 encoded with headers: 'name,email'.
# 2. A sample CSV is auto-generated if 'users.csv' does not exist yet.
# 3. Emails are normalized (lowercase/stripped) and enforced as UNIQUE in SQLite.

CSV_FILE = "users.csv"
DB_NAME = "users.db"


def ensure_sample_csv(csv_path: str) -> None:
    if not Path(csv_path).exists():
        with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "email"])
            writer.writerow(["Adib Shaikh", "adib.shaikh@example.com"])
            writer.writerow(["Prashant PVN", "prashant@example.com"])
            writer.writerow(["Invalid User", "not-an-email"])  # Tested for validation


def import_csv_to_db(csv_path: str, db_path: str) -> None:
    inserted, skipped = 0, 0
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)

        with open(csv_path, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not name or "@" not in email:
                    skipped += 1
                    continue

                cursor.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )
                if cursor.rowcount > 0:
                    inserted += 1
                else:
                    skipped += 1

        conn.commit()

    print(f"Import complete -> Inserted: {inserted}, Skipped/Duplicates: {skipped}")


if __name__ == "__main__":
    ensure_sample_csv(CSV_FILE)
    import_csv_to_db(CSV_FILE, DB_NAME)