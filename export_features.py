import pandas as pd
from pathlib import Path


INPUT_FILE = Path(
    "data/processed/BTCUSDT_1h_features.parquet"
)

OUTPUT_FILE = Path(
    "data/processed/BTCUSDT_1h_features.csv"
)


def main():

    print("Loading parquet file...")

    df = pd.read_parquet(INPUT_FILE)

    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(f"\nCSV saved:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()