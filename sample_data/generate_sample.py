"""Generate realistic sample sales data for testing."""
import random
import csv
from datetime import date, timedelta
from pathlib import Path

PRODUCTS = [
    ("Laptop Pro", "Electronics", 120000),
    ("Wireless Mouse", "Electronics", 3500),
    ("USB-C Hub", "Electronics", 8000),
    ("Office Chair", "Furniture", 45000),
    ("Standing Desk", "Furniture", 78000),
    ("Notebook A4", "Stationery", 500),
    ("Ballpoint Pen Set", "Stationery", 800),
    ("Whiteboard", "Furniture", 15000),
    ("Monitor 27inch", "Electronics", 55000),
    ("Keyboard Mechanical", "Electronics", 12000),
]

SALES_REPS = ["Tanaka", "Suzuki", "Sato", "Yamamoto", "Watanabe"]
REGIONS = ["Tokyo", "Osaka", "Nagoya", "Fukuoka", "Sapporo"]


def generate(output_path: Path, num_rows: int = 500, seed: int = 42) -> None:
    random.seed(seed)
    start = date(2024, 1, 1)

    rows = []
    for _ in range(num_rows):
        product, category, unit_price = random.choice(PRODUCTS)
        unit_price = int(unit_price * random.uniform(0.9, 1.1))
        quantity = random.randint(1, 20)
        sale_date = start + timedelta(days=random.randint(0, 364))

        # Intentionally add some dirty data for cleaning demo
        if random.random() < 0.03:
            quantity = None  # missing value
        if random.random() < 0.02:
            rows.append(rows[-1].copy() if rows else {})  # duplicate

        rows.append({
            "date": sale_date.isoformat(),
            "product": product,
            "category": category,
            "quantity": quantity,
            "unit_price": unit_price,
            "sales_rep": random.choice(SALES_REPS),
            "region": random.choice(REGIONS),
        })

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} rows -> {output_path}")


if __name__ == "__main__":
    generate(Path(__file__).parent / "sales_2024.csv")
