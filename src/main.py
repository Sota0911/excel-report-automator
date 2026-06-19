"""CLI entry point for excel-report-automator."""
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from loader import load_file, load_directory
from cleaner import clean
from analyzer import monthly_summary, category_summary, top_products, region_summary
from reporter import generate

app = typer.Typer(help="Automate sales CSV/Excel data into a formatted Excel report.")
console = Console()


@app.command()
def run(
    input_path: Path = typer.Argument(..., help="CSV/Excel file or directory containing them"),
    output: Path = typer.Option(Path("output/report.xlsx"), "--output", "-o", help="Output Excel path"),
    top_n: int = typer.Option(10, "--top", "-n", help="Number of top products to show"),
):
    console.print(f"\n[bold cyan]Excel Report Automator[/bold cyan]")
    console.print(f"Input : [yellow]{input_path}[/yellow]")
    console.print(f"Output: [yellow]{output}[/yellow]\n")

    # Load
    with console.status("Loading data..."):
        if input_path.is_dir():
            df_raw = load_directory(input_path)
        else:
            df_raw = load_file(input_path)
    console.print(f"[green]✓[/green] Loaded {len(df_raw):,} rows")

    # Clean
    with console.status("Cleaning data..."):
        df_clean, stats = clean(df_raw)

    table = Table(title="Data Quality Report", show_header=True)
    table.add_column("Metric", style="cyan")
    table.add_column("Count", justify="right")
    table.add_row("Original rows", f"{stats['original_rows']:,}")
    table.add_row("Duplicates removed", f"{stats['duplicates_removed']:,}")
    table.add_row("Invalid dates removed", f"{stats['invalid_dates_removed']:,}")
    table.add_row("Missing values removed", f"{stats['missing_values_removed']:,}")
    table.add_row("[bold green]Clean rows[/bold green]", f"[bold green]{stats['clean_rows']:,}[/bold green]")
    console.print(table)

    # Analyze
    with console.status("Analyzing..."):
        monthly = monthly_summary(df_clean)
        by_cat = category_summary(df_clean)
        top_prods = top_products(df_clean, n=top_n)
        by_region = region_summary(df_clean)

    # Report
    with console.status("Generating Excel report..."):
        generate(output, df_clean, monthly, by_cat, top_prods, by_region, stats)

    console.print(f"\n[bold green]✓ Report saved to {output}[/bold green]")


if __name__ == "__main__":
    app()
