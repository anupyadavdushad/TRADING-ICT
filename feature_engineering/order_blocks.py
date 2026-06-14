import numpy as np
import pandas as pd


# =====================================================
# ORDER BLOCK DETECTION
# =====================================================

def detect_order_blocks(
    df: pd.DataFrame,
    displacement_factor: float = 1.5,
    lookback: int = 20
):

    bullish_ob = np.zeros(
        len(df),
        dtype=np.int8
    )

    bearish_ob = np.zeros(
        len(df),
        dtype=np.int8
    )

    ob_high = np.full(
        len(df),
        np.nan
    )

    ob_low = np.full(
        len(df),
        np.nan
    )

    ob_range = np.full(
        len(df),
        np.nan
    )

    body_size = (
        df["close"] - df["open"]
    ).abs()

    avg_body = (
        body_size
        .rolling(lookback)
        .mean()
    )

    for i in range(1, len(df)):

        if pd.isna(avg_body.iloc[i]):
            continue

        current_body = body_size.iloc[i]

        displacement = (
            current_body >
            avg_body.iloc[i] * displacement_factor
        )

        if not displacement:
            continue

        prev_open = df.iloc[i - 1]["open"]
        prev_close = df.iloc[i - 1]["close"]

        current_open = df.iloc[i]["open"]
        current_close = df.iloc[i]["close"]

        # ==================================
        # Bullish Order Block
        # ==================================

        if (
            prev_close < prev_open
            and
            current_close > current_open
        ):

            bullish_ob[i - 1] = 1

            ob_high[i - 1] = (
                df.iloc[i - 1]["high"]
            )

            ob_low[i - 1] = (
                df.iloc[i - 1]["low"]
            )

            ob_range[i - 1] = (
                ob_high[i - 1]
                - ob_low[i - 1]
            )

        # ==================================
        # Bearish Order Block
        # ==================================

        elif (
            prev_close > prev_open
            and
            current_close < current_open
        ):

            bearish_ob[i - 1] = 1

            ob_high[i - 1] = (
                df.iloc[i - 1]["high"]
            )

            ob_low[i - 1] = (
                df.iloc[i - 1]["low"]
            )

            ob_range[i - 1] = (
                ob_high[i - 1]
                - ob_low[i - 1]
            )

    return (
        bullish_ob,
        bearish_ob,
        ob_high,
        ob_low,
        ob_range
    )


# =====================================================
# FEATURE BUILDER ENTRY POINT
# =====================================================

def add_orderblock_features(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    print("Generating Order Blocks...")

    (
        bullish_ob,
        bearish_ob,
        ob_high,
        ob_low,
        ob_range
    ) = detect_order_blocks(df)

    df["bullish_ob"] = bullish_ob
    df["bearish_ob"] = bearish_ob

    df["ob_high"] = ob_high
    df["ob_low"] = ob_low

    df["ob_range"] = ob_range

    print(
        f"Bullish OBs: {int(df['bullish_ob'].sum())}"
    )

    print(
        f"Bearish OBs: {int(df['bearish_ob'].sum())}"
    )

    return df


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    df = pd.read_parquet(
        "data/raw/BTCUSDT_1h.parquet"
    )

    df = add_orderblock_features(df)

    print(
        df[
            [
                "bullish_ob",
                "bearish_ob",
                "ob_range"
            ]
        ].tail()
    )