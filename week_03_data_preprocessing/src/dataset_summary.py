from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "news.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} news article records.")
    fakes = sum(1 for r in rows if r["label"].lower() == "fake")
    print(f"Fake / Misinformation Count: {fakes} ({fakes/len(rows)*100:.1f}%)")
    print(f"Verified Real Count        : {len(rows)-fakes}")

if __name__ == '__main__':
    main()
