from pathlib import Path
from datetime import datetime
import time

import pandas as pd
import requests

from utils import interval_to_ms

BASE_URL = "https://api.binance.com/api/v3/klines"

DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(parents=True, exist_ok=True)

MAX_LIMIT = 1000


def get_klines(
    symbol: str,
    interval: str,
    start_ms: int,
    end_ms: int
) -> list:

    params = {
        "symbol": symbol,
        "interval": interval,
        "startTime": start_ms,
        "endTime": end_ms,
        "limit": MAX_LIMIT
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def download_history(
    symbol: str,
    interval: str,
    start_date: str,
    end_date: str
):

    start_ms = int(
        pd.Timestamp(start_date).timestamp() * 1000
    )

    end_ms = int(
        pd.Timestamp(end_date).timestamp() * 1000
    )

    all_rows = []

    while start_ms < end_ms:

        candles = get_klines(
            symbol=symbol,
            interval=interval,
            start_ms=start_ms,
            end_ms=end_ms
        )

        if not candles:
            break

        all_rows.extend(candles)

        last_open_time = candles[-1][0]

        start_ms = last_open_time + interval_to_ms(interval)

        print(
            f"Downloaded: {len(all_rows):,} candles",
            end="\r"
        )

        time.sleep(0.1)

    columns = [
        "open_time",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "close_time",
        "quote_asset_volume",
        "trades",
        "taker_buy_base",
        "taker_buy_quote",
        "ignore"
    ]

    df = pd.DataFrame(
        all_rows,
        columns=columns
    )

    if df.empty:
        raise ValueError(
            "No data downloaded."
        )

    df["open_time"] = pd.to_datetime(
        df["open_time"],
        unit="ms"
    )

    df["close_time"] = pd.to_datetime(
        df["close_time"],
        unit="ms"
    )

    numeric_cols = [
        "open",
        "high",
        "low",
        "close",
        "volume"
    ]

    for col in numeric_cols:
        df[col] = df[col].astype(float)

    df = df.drop_duplicates(
        subset=["open_time"]
    )

    df = df.sort_values(
        "open_time"
    ).reset_index(drop=True)

    filename = (
        DATA_DIR /
        f"{symbol}_{interval}.parquet"
    )

    df.to_parquet(
        filename,
        index=False
    )

    print("\nSaved:")
    print(filename)

    print(f"Rows: {len(df):,}")


if __name__ == "__main__":

    download_history(
        symbol="BTCUSDT",
        interval="1h",
        start_date="2020-01-01",
        end_date=str(
            datetime.utcnow().date()
        )
    )