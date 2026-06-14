import numpy as np
import pandas as pd


# =====================================================
# SESSION FEATURES
# =====================================================

def add_session_features(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    print("Generating session features...")

    # -----------------------------------
    # Convert timestamp
    # -----------------------------------

    timestamps = pd.to_datetime(
        df["open_time"],
        unit="ms",
        utc=True
    )

    hours = timestamps.dt.hour
    weekdays = timestamps.dt.dayofweek

    # -----------------------------------
    # Trading Sessions
    # -----------------------------------

    df["asia_session"] = (
        (hours >= 0) &
        (hours < 8)
    ).astype(np.int8)

    df["london_session"] = (
        (hours >= 8) &
        (hours < 16)
    ).astype(np.int8)

    df["newyork_session"] = (
        (hours >= 13) &
        (hours < 21)
    ).astype(np.int8)

    # -----------------------------------
    # London / NY Overlap
    # -----------------------------------

    df["london_ny_overlap"] = (
        (hours >= 13) &
        (hours < 16)
    ).astype(np.int8)

    # -----------------------------------
    # Session Opens
    # -----------------------------------

    df["london_open_hour"] = (
        hours == 8
    ).astype(np.int8)

    df["newyork_open_hour"] = (
        hours == 13
    ).astype(np.int8)

    # -----------------------------------
    # Hour Features
    # -----------------------------------

    df["hour"] = hours

    df["hour_sin"] = np.sin(
        2 * np.pi * hours / 24
    )

    df["hour_cos"] = np.cos(
        2 * np.pi * hours / 24
    )

    # -----------------------------------
    # Day Features
    # -----------------------------------

    df["day_of_week"] = weekdays

    df["weekday_sin"] = np.sin(
        2 * np.pi * weekdays / 7
    )

    df["weekday_cos"] = np.cos(
        2 * np.pi * weekdays / 7
    )

    print(
        f"Asia candles: {int(df['asia_session'].sum())}"
    )

    print(
        f"London candles: {int(df['london_session'].sum())}"
    )

    print(
        f"New York candles: {int(df['newyork_session'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    df = add_session_features(df)

    print(
        df[
            [
                "hour",
                "asia_session",
                "london_session",
                "newyork_session"
            ]
        ].head()
    )