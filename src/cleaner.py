"""Clean raw sales data: deduplicate, fix types, handle missing values."""
import pandas as pd


REQUIRED_COLUMNS = {"date", "product", "category", "quantity", "unit_price"}


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    stats: dict = {"original_rows": len(df)}

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Remove fully empty rows and duplicates
    df = df.dropna(how="all")
    before_dedup = len(df)
    df = df.drop_duplicates()
    stats["duplicates_removed"] = before_dedup - len(df)

    # Parse dates
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    invalid_dates = df["date"].isna().sum()
    df = df.dropna(subset=["date"])
    stats["invalid_dates_removed"] = int(invalid_dates)

    # Numeric columns
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    before_missing = len(df)
    df = df.dropna(subset=["quantity", "unit_price"])
    stats["missing_values_removed"] = before_missing - len(df)

    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(int)

    # Derived columns
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["year_month"] = df["date"].dt.to_period("M").astype(str)

    df = df.sort_values("date").reset_index(drop=True)
    stats["clean_rows"] = len(df)
    return df, stats
