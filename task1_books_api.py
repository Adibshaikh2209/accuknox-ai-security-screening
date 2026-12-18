import sqlite3
import requests

# ASSUMPTIONS:
# 1. Endpoint returns JSON list of dicts: [{"title": str, "author": str, "publication_year": int}, ...]
# 2. Fallback mock data is used if the placeholder API URL is unreachable so the script remains runnable.
# 3. Parameterized queries (?) are used strictly to prevent SQL injection.

API_URL = "https://api.example.com/v1/books"
DB_NAME = "library.db"


def fetch_books(url: str) -> list[dict]:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        # Fallback payload for standalone execution
        return [
            {
                "title": "Designing Data-Intensive Applications",
                "author": "Martin Kleppmann",
                "publication_year": 2017,
            },
            {
                "title": "The Web Application Hacker's Handbook",
                "author": "Dafydd Stuttard",
                "publication_year": 2011,
            },
            {
                "title": "Zero Trust Networks",
                "author": "Evan Gilman",
                "publication_year": 2017,
            },
        ]


def store_and_display_books(books: list[dict], db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER,
                UNIQUE(title, author)
            )
        """)

        for book in books:
            cursor.execute(
                """
                INSERT OR IGNORE INTO books (title, author, publication_year)
                VALUES (?, ?, ?)
                """,
                (
                    book.get("title"),
                    book.get("author"),
                    book.get("publication_year"),
                ),
            )
        conn.commit()

        cursor.execute(
            "SELECT id, title, author, publication_year FROM books"
        )
        rows = cursor.fetchall()
        print(f"{'ID':<4} | {'Title':<42} | {'Author':<20} | {'Year'}")
        print("-" * 80)
        for row in rows:
            print(f"{row[0]:<4} | {row[1]:<42} | {row[2]:<20} | {row[3]}")


if __name__ == "__main__":
    book_data = fetch_books(API_URL)
    store_and_display_books(book_data, DB_NAME)