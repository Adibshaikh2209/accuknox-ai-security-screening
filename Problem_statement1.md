# AccuKnox AI Security Engineer — Screening Assessment

This repository contains my solutions for the AccuKnox AI Security Engineer screening tasks, built with defensive coding practices including parameterized SQL queries, input validation, and offline fallback payloads.

## Repository Structure
- `task1_books_api.py` — Fetches book records from a REST API, stores them in SQLite (`library.db`), and prints the stored table.
- `task2_scores_viz.py` — Fetches student test scores from an API, calculates the class average, and saves a bar chart (`student_scores.png`).
- `task3_csv_to_sqlite.py` — Reads user data from `users.csv`, validates and normalizes entries, and inserts them into SQLite (`users.db`).
- `student_scores.png` — Generated bar chart output from Task 2.
- `users.csv` — Sample input CSV used in Task 3.
- `requirements.txt` — Python dependencies (`requests`, `matplotlib`).
- `PROBLEM_STATEMENTS.md` — Written responses to the conceptual problem statements.

## Setup & Execution
```bash
python -m venv .venv
# On Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt

python task1_books_api.py
python task2_scores_viz.py
python task3_csv_to_sqlite.py

```

## Code Overview & Documented Assumptions

### 1. API Data Retrieval and Storage (`task1_books_api.py`)

* **What it does:** Connects to a REST API returning a JSON list of books (`title`, `author`, `publication_year`), initializes a local SQLite database (`library.db`), inserts unique records, and prints a formatted table to the console.
* **Assumptions & Security Choices:**
* Since no live endpoint was specified, a placeholder URL is used with a realistic fallback mock payload so the script remains runnable offline.
* Parameterized SQL queries (`?`) are used strictly to prevent SQL injection.
* A `UNIQUE(title, author)` constraint with `INSERT OR IGNORE` prevents duplicate entries on repeated runs.



### 2. Data Processing and Visualization (`task2_scores_viz.py`)

* **What it does:** Retrieves student test scores from an API, computes the mean score (`86.80` on the sample dataset), and plots each student's score against the class average line.
* **Assumptions & Design Choices:**
* Assumes the API returns JSON objects with `student_name` and `score` on a `0–100` scale.
* Includes a fallback dataset when the placeholder URL is unreachable.
* Saves the figure directly to `student_scores.png` (150 DPI) for headless/server compatibility.



### 3. CSV Data Import to a Database (`task3_csv_to_sqlite.py`)

* **What it does:** Auto-generates a sample `users.csv` (if missing), reads each row using `csv.DictReader`, validates and normalizes the data, and inserts valid rows into `users.db`.
* **Assumptions & Security Choices:**
* Assumes UTF-8 CSV encoding with `name,email` headers.
* Normalizes emails (lowercase, stripped whitespace), checks for basic `@` formatting, and skips malformed rows cleanly.
* Uses parameterized queries and a `UNIQUE` constraint on `email`.



## Execution Output

```text
python task1_books_api.py
ID   | Title                                      | Author               | Year
--------------------------------------------------------------------------------
1    | Designing Data-Intensive Applications      | Martin Kleppmann     | 2017
2    | The Web Application Hacker's Handbook      | Dafydd Stuttard      | 2011
3    | Zero Trust Networks                        | Evan Gilman          | 2017

python task2_scores_viz.py
Total Students: 5 | Average Score: 86.80
Chart saved to student_scores.png

python task3_csv_to_sqlite.py
Import complete -> Inserted: 2, Skipped/Duplicates: 1
```
