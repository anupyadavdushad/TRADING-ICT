from pathlib import Path

import pandas as pd

from utils import interval_to_ms


def load_data(filepath):

    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(filepath)

    return pd.read_parquet(filepath)


def check_duplicates(df):

    duplicates = df["open_time"].duplicated().sum()

    print(f"Duplicate candles: {duplicates}")

    return duplicates


def check_missing_candles(df, interval):

    expected_gap = interval_to_ms(interval)

    gaps = (
        df["open_time"]
        .diff()
        .dt.total_seconds()
        * 1000
    )

    missing = gaps[gaps > expected_gap]

    print(f"Missing gaps: {len(missing)}")

    return missing


def check_nulls(df):

    null_count = df.isnull().sum().sum()

    print(f"Null values: {null_count}")

    return null_count


def check_sorting(df):

    sorted_ok = (
        df["open_time"]
        .is_monotonic_increasing
    )

    print(f"Sorted: {sorted_ok}")

    return sorted_ok


def check_ohlc_logic(df):

    bad_rows = df[
        (df["high"] < df["open"]) |
        (df["high"] < df["close"]) |
        (df["low"] > df["open"]) |
        (df["low"] > df["close"])
    ]

    print(
        f"OHLC violations: {len(bad_rows)}"
    )

    return bad_rows




if __name__ == "__main__":

    FILE = "data/raw/BTCUSDT_1h.parquet"

    df = load_data(FILE)

    check_sorting(df)

    check_duplicates(df)

    check_nulls(df)

    check_missing_candles(
        df,
        interval="1h"
    )

    check_ohlc_logic(df)


    