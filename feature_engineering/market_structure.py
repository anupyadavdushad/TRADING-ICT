import numpy as np
import pandas as pd


# =====================================================
# SWING HIGHS
# =====================================================

def detect_swing_highs(
    df: pd.DataFrame,
    lookback: int = 3
) -> np.ndarray:

    highs = df["high"].values

    swing_high = np.zeros(
        len(df),
        dtype=np.int8
    )

    for i in range(
        lookback,
        len(df) - lookback
    ):

        current = highs[i]

        left = highs[
            i - lookback:i
        ]

        right = highs[
            i + 1:i + lookback + 1
        ]

        if (
            current > left.max()
            and
            current > right.max()
        ):
            swing_high[i] = 1

    return swing_high


# =====================================================
# SWING LOWS
# =====================================================

def detect_swing_lows(
    df: pd.DataFrame,
    lookback: int = 3
) -> np.ndarray:

    lows = df["low"].values

    swing_low = np.zeros(
        len(df),
        dtype=np.int8
    )

    for i in range(
        lookback,
        len(df) - lookback
    ):

        current = lows[i]

        left = lows[
            i - lookback:i
        ]

        right = lows[
            i + 1:i + lookback + 1
        ]

        if (
            current < left.min()
            and
            current < right.min()
        ):
            swing_low[i] = 1

    return swing_low


# =====================================================
# FEATURE BUILDER ENTRY POINT
# =====================================================

def add_market_structure(
    df: pd.DataFrame,
    lookback: int = 3
) -> pd.DataFrame:

    df = df.copy()

    print("Generating swing highs...")

    df["swing_high"] = detect_swing_highs(
        df,
        lookback
    )

    print("Generating swing lows...")

    df["swing_low"] = detect_swing_lows(
        df,
        lookback
    )

    df["swing_high_price"] = np.where(
        df["swing_high"] == 1,
        df["high"],
        np.nan
    )

    df["swing_low_price"] = np.where(
        df["swing_low"] == 1,
        df["low"],
        np.nan
    )

    print(
        f"Swing Highs: {int(df['swing_high'].sum())}"
    )

    print(
        f"Swing Lows : {int(df['swing_low'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    df = add_market_structure(df)

    print(df.head())