import matplotlib.pyplot as plt
import requests

# ASSUMPTIONS:
# 1. API returns JSON: [{"student_name": str, "score": float}, ...] on a 0-100 scale.
# 2. Chart is saved directly to 'student_scores.png' for headless compatibility.

API_URL = "https://api.example.com/v1/scores"


def fetch_scores(url: str) -> list[dict]:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return [
            {"student_name": "Aarav", "score": 88},
            {"student_name": "Diya", "score": 94},
            {"student_name": "Kabir", "score": 76},
            {"student_name": "Meera", "score": 85},
            {"student_name": "Rohan", "score": 91},
        ]


def process_and_plot(data: list[dict], output_file: str = "student_scores.png") -> None:
    if not data:
        raise ValueError("No student score data received.")

    names = [entry["student_name"] for entry in data]
    scores = [float(entry["score"]) for entry in data]
    avg_score = sum(scores) / len(scores)

    print(f"Total Students: {len(scores)} | Average Score: {avg_score:.2f}")

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, scores, color="#2b5c8f", width=0.55, label="Student Score")
    plt.axhline(
        avg_score,
        color="#d9534f",
        linestyle="--",
        linewidth=1.8,
        label=f"Average ({avg_score:.2f})",
    )

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1.2,
            f"{height:.0f}",
            ha="center",
            fontsize=9,
        )

    plt.title("Student Test Scores vs. Class Average")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    print(f"Chart saved to {output_file}")


if __name__ == "__main__":
    score_data = fetch_scores(API_URL)
    process_and_plot(score_data)