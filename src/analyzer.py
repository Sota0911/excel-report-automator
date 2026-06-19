"""Aggregate cleaned sales data into summary tables."""
import pandas as pd


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.groupby("year_month")
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity=("quantity", "sum"),
            num_transactions=("revenue", "count"),
        )
        .reset_index()
    )
    summary["mom_growth"] = summary["total_revenue"].pct_change() * 100
    return summary


def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category")
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity=("quantity", "sum"),
            avg_unit_price=("unit_price", "mean"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["product", "category"])
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity=("quantity", "sum"),
        )
        .sort_values("total_revenue", ascending=False)
        .head(n)
        .reset_index()
    )


def region_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region")
        .agg(total_revenue=("revenue", "sum"))
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )
