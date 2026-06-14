import numpy as np
import pandas as pd


# =====================================================
# EQUAL HIGHS
# =====================================================

def detect_equal_highs(
    df: pd.DataFrame,
    threshold_pct: float = 0.001
):

    equal_highs = np.zeros(
        len(df),
        dtype=np.int8
    )

    swing_high_idx = np.where(
        df["swing_high"] == 1
    )[0]

    highs = df["high"].values

    for i in range(1, len(swing_high_idx)):

        current_idx = swing_high_idx[i]
        previous_idx = swing_high_idx[i - 1]

        current_high = highs[current_idx]
        previous_high = highs[previous_idx]

        pct_diff = abs(
            current_high - previous_high
        ) / previous_high

        if pct_diff <= threshold_pct:
            equal_highs[current_idx] = 1

    return equal_highs


# =====================================================
# EQUAL LOWS
# =====================================================

def detect_equal_lows(
    df: pd.DataFrame,
    threshold_pct: float = 0.001
):

    equal_lows = np.zeros(
        len(df),
        dtype=np.int8
    )

    swing_low_idx = np.where(
        df["swing_low"] == 1
    )[0]

    lows = df["low"].values

    for i in range(1, len(swing_low_idx)):

        current_idx = swing_low_idx[i]
        previous_idx = swing_low_idx[i - 1]

        current_low = lows[current_idx]
        previous_low = lows[previous_idx]

        pct_diff = abs(
            current_low - previous_low
        ) / previous_low

        if pct_diff <= threshold_pct:
            equal_lows[current_idx] = 1

    return equal_lows


# =====================================================
# FEATURE BUILDER ENTRY POINT
# =====================================================

def add_liquidity_features(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    print("Generating liquidity features...")

    df["equal_highs"] = detect_equal_highs(df)

    df["equal_lows"] = detect_equal_lows(df)

    # ICT terminology

    df["buy_side_liquidity"] = (
        df["equal_highs"]
    )

    df["sell_side_liquidity"] = (
        df["equal_lows"]
    )

    print(
        f"Equal Highs: {int(df['equal_highs'].sum())}"
    )

    print(
        f"Equal Lows : {int(df['equal_lows'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    from market_structure import (
        add_market_structure
    )

    df = add_market_structure(df)

    df = add_liquidity_features(df)

    print(
        df[
            [
                "equal_highs",
                "equal_lows",
                "buy_side_liquidity",
                "sell_side_liquidity"
            ]
        ].tail()
    )