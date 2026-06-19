import pandas as pd
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from cleaner import clean


def make_df(**overrides):
    base = {
        "date": ["2024-01-15", "2024-02-20", "2024-03-10"],
        "product": ["Laptop", "Mouse", "Keyboard"],
        "category": ["Electronics"] * 3,
        "quantity": [2, 5, 1],
        "unit_price": [100000, 3500, 12000],
        "sales_rep": ["Tanaka"] * 3,
        "region": ["Tokyo"] * 3,
    }
    base.update(overrides)
    return pd.DataFrame(base)


def test_clean_basic():
    df, stats = clean(make_df())
    assert stats["clean_rows"] == 3
    assert "revenue" in df.columns
    assert "year_month" in df.columns


def test_revenue_calculated():
    df, _ = clean(make_df())
    assert df["revenue"].iloc[0] == 200000  # 2 * 100000


def test_duplicates_removed():
    base = make_df()
    df_with_dup = pd.concat([base, base.iloc[[0]]], ignore_index=True)
    _, stats = clean(df_with_dup)
    assert stats["duplicates_removed"] == 1


def test_missing_quantity_removed():
    df = make_df(quantity=[None, 5, 1])
    _, stats = clean(df)
    assert stats["missing_values_removed"] == 1


def test_missing_required_column_raises():
    df = make_df()
    df = df.drop(columns=["quantity"])
    with pytest.raises(ValueError, match="Missing required columns"):
        clean(df)
