"""Write analysis results to a formatted Excel workbook."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill, numbers
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows


# ── Style constants ────────────────────────────────────────────────────────────
HEADER_FILL = PatternFill("solid", fgColor="2E4057")
HEADER_FONT = Font(color="FFFFFF", bold=True)
ACCENT_FILL = PatternFill("solid", fgColor="E8F4F8")
TITLE_FONT = Font(size=14, bold=True, color="2E4057")


def _write_df(ws, df: pd.DataFrame, start_row: int = 1) -> None:
    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), start_row):
        for c_idx, value in enumerate(row, 1):
            cell = ws.cell(row=r_idx, column=c_idx, value=value)
            if r_idx == start_row:
                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
                cell.alignment = Alignment(horizontal="center")
            elif r_idx % 2 == 0:
                cell.fill = ACCENT_FILL

    # Auto-fit column widths
    for col in ws.iter_cols(min_row=start_row, max_row=ws.max_row):
        length = max(len(str(cell.value or "")) for cell in col) + 4
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(length, 40)


def _add_bar_chart(ws, title: str, data_ref: Reference, cats_ref: Reference,
                   anchor: str) -> None:
    chart = BarChart()
    chart.type = "col"
    chart.title = title
    chart.style = 10
    chart.y_axis.title = "Revenue (JPY)"
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.width = 20
    chart.height = 12
    ws.add_chart(chart, anchor)


def generate(
    output_path: Path,
    df_clean: pd.DataFrame,
    monthly: pd.DataFrame,
    by_category: pd.DataFrame,
    top_prods: pd.DataFrame,
    by_region: pd.DataFrame,
    clean_stats: dict,
) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    # ── Sheet 1: Summary ──────────────────────────────────────────────────────
    ws_sum = wb.create_sheet("Summary")
    ws_sum["A1"] = "Sales Report — Annual Summary"
    ws_sum["A1"].font = TITLE_FONT

    total_rev = df_clean["revenue"].sum()
    total_qty = df_clean["quantity"].sum()
    ws_sum["A3"] = "Total Revenue"
    ws_sum["B3"] = total_rev
    ws_sum["B3"].number_format = '#,##0'
    ws_sum["A4"] = "Total Quantity Sold"
    ws_sum["B4"] = int(total_qty)
    ws_sum["A5"] = "Total Transactions"
    ws_sum["B5"] = int(clean_stats["clean_rows"])

    _write_df(ws_sum, monthly, start_row=7)

    # Bar chart: monthly revenue
    last_row = 7 + len(monthly)
    data_ref = Reference(ws_sum, min_col=2, min_row=7, max_row=last_row)
    cats_ref = Reference(ws_sum, min_col=1, min_row=8, max_row=last_row)
    _add_bar_chart(ws_sum, "Monthly Revenue", data_ref, cats_ref, "E7")

    # ── Sheet 2: By Category ─────────────────────────────────────────────────
    ws_cat = wb.create_sheet("By Category")
    ws_cat["A1"] = "Revenue by Category"
    ws_cat["A1"].font = TITLE_FONT
    _write_df(ws_cat, by_category, start_row=3)

    last_row_cat = 3 + len(by_category)
    data_ref2 = Reference(ws_cat, min_col=2, min_row=3, max_row=last_row_cat)
    cats_ref2 = Reference(ws_cat, min_col=1, min_row=4, max_row=last_row_cat)
    _add_bar_chart(ws_cat, "Revenue by Category", data_ref2, cats_ref2, "E3")

    # ── Sheet 3: Top Products ─────────────────────────────────────────────────
    ws_top = wb.create_sheet("Top Products")
    ws_top["A1"] = "Top 10 Products by Revenue"
    ws_top["A1"].font = TITLE_FONT
    _write_df(ws_top, top_prods, start_row=3)

    # ── Sheet 4: By Region ────────────────────────────────────────────────────
    ws_reg = wb.create_sheet("By Region")
    ws_reg["A1"] = "Revenue by Region"
    ws_reg["A1"].font = TITLE_FONT
    _write_df(ws_reg, by_region, start_row=3)

    # ── Sheet 5: Raw Data ─────────────────────────────────────────────────────
    ws_raw = wb.create_sheet("Raw Data")
    ws_raw["A1"] = "Cleaned Data"
    ws_raw["A1"].font = TITLE_FONT
    display_cols = ["date", "product", "category", "quantity", "unit_price", "revenue",
                    "sales_rep", "region"]
    _write_df(ws_raw, df_clean[display_cols], start_row=3)
    ws_raw.freeze_panes = "A4"
    ws_raw.auto_filter.ref = f"A3:{get_column_letter(len(display_cols))}3"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
