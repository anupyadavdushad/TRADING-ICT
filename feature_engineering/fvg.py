import numpy as np
import pandas as pd


# =====================================================
# FAIR VALUE GAPS
# =====================================================

def detect_fvg(df: pd.DataFrame):

    bullish_fvg = np.zeros(
        len(df),
        dtype=np.int8
    )

    bearish_fvg = np.zeros(
        len(df),
        dtype=np.int8
    )

    fvg_size = np.zeros(
        len(df),
        dtype=np.float32
    )

    fvg_upper = np.full(
        len(df),
        np.nan
    )

    fvg_lower = np.full(
        len(df),
        np.nan
    )

    highs = df["high"].values
    lows = df["low"].values

    for i in range(2, len(df)):

        candle1_high = highs[i - 2]
        candle1_low = lows[i - 2]

        candle3_high = highs[i]
        candle3_low = lows[i]

        # ==========================
        # Bullish FVG
        # ==========================

        if candle1_high < candle3_low:

            bullish_fvg[i] = 1

            fvg_lower[i] = candle1_high
            fvg_upper[i] = candle3_low

            fvg_size[i] = (
                candle3_low
                - candle1_high
            )

        # ==========================
        # Bearish FVG
        # ==========================

        elif candle1_low > candle3_high:

            bearish_fvg[i] = 1

            fvg_lower[i] = candle3_high
            fvg_upper[i] = candle1_low

            fvg_size[i] = (
                candle1_low
                - candle3_high
            )

    return (
        bullish_fvg,
        bearish_fvg,
        fvg_size,
        fvg_upper,
        fvg_lower
    )


# =====================================================
# FEATURE BUILDER ENTRY POINT
# =====================================================

def add_fvg_features(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    print("Generating FVG features...")

    (
        bullish_fvg,
        bearish_fvg,
        fvg_size,
        fvg_upper,
        fvg_lower
    ) = detect_fvg(df)

    df["bullish_fvg"] = bullish_fvg
    df["bearish_fvg"] = bearish_fvg

    df["fvg_size"] = fvg_size

    df["fvg_upper"] = fvg_upper
    df["fvg_lower"] = fvg_lower

    print(
        f"Bullish FVGs: {int(df['bullish_fvg'].sum())}"
    )

    print(
        f"Bearish FVGs: {int(df['bearish_fvg'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    df = add_fvg_features(df)

    print(
        df[
            [
                "bullish_fvg",
                "bearish_fvg",
                "fvg_size"
            ]
        ].tail()
    )