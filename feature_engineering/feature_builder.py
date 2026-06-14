from pathlib import Path
import pandas as pd

from market_structure import add_market_structure
from liquidity import add_liquidity_features
from fvg import add_fvg_features
from order_blocks import add_orderblock_features
from sessions import add_session_features
from premium_discount import add_premium_discount


RAW_FILE = Path(
    "data/raw/BTCUSDT_1h.parquet"
)

OUTPUT_FILE = Path(
    "data/processed/BTCUSDT_1h_features.parquet"
)


def main():

    print("Loading raw data...")

    df = pd.read_parquet(RAW_FILE)

    print(f"Rows: {len(df):,}")

    print("Adding market structure...")
    df = add_market_structure(df)

    print("Adding liquidity...")
    df = add_liquidity_features(df)

    print("Adding FVG...")
    df = add_fvg_features(df)

    print("Adding order blocks...")
    df = add_orderblock_features(df)

    print("Adding sessions...")
    df = add_session_features(df)

    print("Adding premium/discount...")
    df = add_premium_discount(df)

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        OUTPUT_FILE,
        index=False
    )

    print("\nDone.")
    print(f"Saved: {OUTPUT_FILE}")

    print("\nColumns:")
    print(len(df.columns))


if __name__ == "__main__":
    main()