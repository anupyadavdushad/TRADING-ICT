import numpy as np
import pandas as pd


# =====================================================
# PREMIUM / DISCOUNT
# =====================================================

def add_premium_discount(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    print("Generating Premium/Discount features...")

    range_high = np.full(
        len(df),
        np.nan
    )

    range_low = np.full(
        len(df),
        np.nan
    )

    last_swing_high = np.nan
    last_swing_low = np.nan

    # -----------------------------------
    # Build dealing range
    # -----------------------------------

    for i in range(len(df)):

        if df.iloc[i]["swing_high"] == 1:
            last_swing_high = df.iloc[i]["high"]

        if df.iloc[i]["swing_low"] == 1:
            last_swing_low = df.iloc[i]["low"]

        range_high[i] = last_swing_high
        range_low[i] = last_swing_low

    df["dealing_range_high"] = range_high
    df["dealing_range_low"] = range_low

    # -----------------------------------
    # Equilibrium
    # -----------------------------------

    df["equilibrium"] = (
        df["dealing_range_high"]
        + df["dealing_range_low"]
    ) / 2

    close_price = df["close"]

    # -----------------------------------
    # Premium / Discount Zones
    # -----------------------------------

    df["premium_zone"] = (
        close_price >
        df["equilibrium"]
    ).astype(np.int8)

    df["discount_zone"] = (
        close_price <
        df["equilibrium"]
    ).astype(np.int8)

    # -----------------------------------
    # Distance from EQ
    # -----------------------------------

    df["distance_from_eq"] = (
        close_price
        - df["equilibrium"]
    )

    # -----------------------------------
    # Premium Percentage
    # -----------------------------------

    range_size = (
        df["dealing_range_high"]
        - df["dealing_range_low"]
    )

    df["premium_pct"] = np.where(
        range_size > 0,
        (
            close_price
            - df["dealing_range_low"]
        ) / range_size,
        np.nan
    )

    print(
        f"Premium candles : {int(df['premium_zone'].sum())}"
    )

    print(
        f"Discount candles: {int(df['discount_zone'].sum())}"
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

    df = add_premium_discount(df)

    print(
        df[
            [
                "equilibrium",
                "premium_zone",
                "discount_zone",
                "premium_pct"
            ]
        ].tail()
    )