from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "news.csv")
    cleaned = []
    for r in raw:
        headline = r["headline"].strip()
        content = r["content"].strip()
        src_rating = max(0.0, min(1.0, float(r["source_rating"])))
        lbl = r["label"].strip().title()

        cleaned.append({
            "news_id": r["news_id"].strip(),
            "headline": headline,
            "content": content,
            "source_rating": f"{src_rating:.2f}",
            "label": lbl
        })
    write_csv(BASE / "data" / "processed" / "news_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/news_clean.csv")

if __name__ == "__main__":
    clean_data()
