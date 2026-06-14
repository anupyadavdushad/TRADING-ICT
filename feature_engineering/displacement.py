import numpy as np
import pandas as pd


# =====================================================
# DISPLACEMENT FEATURES
# =====================================================

def add_displacement_features(
    df: pd.DataFrame,
    lookback: int = 20,
    displacement_factor: float = 1.5
) -> pd.DataFrame:

    df = df.copy()

    print("Generating displacement features...")

    # -----------------------------------
    # Candle Measurements
    # -----------------------------------

    df["body_size"] = (
        df["close"] - df["open"]
    ).abs()

    df["candle_range"] = (
        df["high"] - df["low"]
    )

    df["body_to_range_ratio"] = np.where(
        df["candle_range"] > 0,
        df["body_size"] / df["candle_range"],
        0
    )

    # -----------------------------------
    # Average Body Size
    # -----------------------------------

    avg_body = (
        df["body_size"]
        .rolling(lookback)
        .mean()
    )

    # -----------------------------------
    # Displacement Strength
    # -----------------------------------

    df["displacement_strength"] = np.where(
        avg_body > 0,
        df["body_size"] / avg_body,
        np.nan
    )

    # -----------------------------------
    # Bullish / Bearish Displacement
    # -----------------------------------

    bullish = (
        (df["close"] > df["open"])
        &
        (df["displacement_strength"] >= displacement_factor)
    )

    bearish = (
        (df["close"] < df["open"])
        &
        (df["displacement_strength"] >= displacement_factor)
    )

    df["bullish_displacement"] = (
        bullish.astype(np.int8)
    )

    df["bearish_displacement"] = (
        bearish.astype(np.int8)
    )

    # -----------------------------------
    # Generic Displacement Flag
    # -----------------------------------

    df["displacement"] = (
        (
            df["displacement_strength"]
            >= displacement_factor
        ).astype(np.int8)
    )

    print(
        f"Displacement candles: "
        f"{int(df['displacement'].sum())}"
    )

    print(
        f"Bullish displacement: "
        f"{int(df['bullish_displacement'].sum())}"
    )

    print(
        f"Bearish displacement: "
        f"{int(df['bearish_displacement'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    df = add_displacement_features(df)

    print(
        df[
            [
                "body_size",
                "candle_range",
                "body_to_range_ratio",
                "displacement_strength",
                "bullish_displacement",
                "bearish_displacement"
            ]
        ].tail()
    )