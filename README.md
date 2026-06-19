# Excel Report Automator

Automate your monthly sales reporting. Feed it CSV or Excel files, get a polished multi-sheet Excel workbook with charts — in seconds.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## What it does

| Input | Output |
|-------|--------|
| Raw CSV / Excel sales data (messy, multi-file OK) | Formatted `.xlsx` report with 5 sheets + charts |

**Output sheets:**
- **Summary** — monthly revenue trend + bar chart
- **By Category** — revenue breakdown per product category
- **Top Products** — top 10 products ranked by revenue
- **By Region** — regional performance
- **Raw Data** — cleaned data with auto-filter & freeze panes

**Data cleaning (automatic):**
- Removes duplicate rows
- Handles missing values
- Auto-detects encoding (UTF-8, Shift-JIS, etc.)
- Parses date formats automatically

## Quickstart

```bash
# 1. Clone
git clone https://github.com/Sota0911/excel-report-automator.git
cd excel-report-automator

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate sample data
python sample_data/generate_sample.py

# 4. Run
python src/main.py sample_data/sales_2024.csv
```

Open `output/report.xlsx` — done.

## Usage

```bash
# Single file
python src/main.py path/to/sales.csv

# Entire folder (merges all CSV/Excel files)
python src/main.py path/to/data_folder/

# Custom output path
python src/main.py sales.csv --output reports/q1_report.xlsx

# Change top-N products
python src/main.py sales.csv --top 20
```

## Supported input formats

| Format | Extension |
|--------|-----------|
| CSV (any encoding) | `.csv` |
| Excel 2007+ | `.xlsx` |
| Excel 97-2003 | `.xls` |

## Required columns

Your data must include these columns (column names are flexible):

| Column | Description |
|--------|-------------|
| `date` | Sale date (any standard format) |
| `product` | Product name |
| `category` | Product category |
| `quantity` | Units sold |
| `unit_price` | Price per unit |

Optional: `sales_rep`, `region`

## Run tests

```bash
pip install pytest
pytest tests/
```

## Tech stack

- **pandas** — data processing
- **openpyxl** — Excel generation & styling
- **matplotlib** — chart rendering
- **typer + rich** — CLI interface

## Use cases

- Monthly sales report automation
- Multi-branch / multi-region data consolidation
- Replacing manual Excel pivot table work
- Data cleaning pipeline for business analysts

## License

MIT
