"""Load CSV or Excel files into a single DataFrame."""
from pathlib import Path

import chardet
import pandas as pd


def _detect_encoding(path: Path) -> str:
    raw = path.read_bytes()
    result = chardet.detect(raw)
    return result.get("encoding") or "utf-8"


def load_file(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        encoding = _detect_encoding(path)
        return pd.read_csv(path, encoding=encoding)
    if suffix in (".xlsx", ".xls"):
        return pd.read_excel(path)
    raise ValueError(f"Unsupported file type: {suffix}")


def load_directory(directory: Path) -> pd.DataFrame:
    """Merge all CSV/Excel files found in a directory into one DataFrame."""
    files = list(directory.glob("*.csv")) + list(directory.glob("*.xlsx"))
    if not files:
        raise FileNotFoundError(f"No CSV or Excel files found in {directory}")

    frames = []
    for f in sorted(files):
        df = load_file(f)
        df["_source_file"] = f.name
        frames.append(df)

    return pd.concat(frames, ignore_index=True)
