
# auto-generated parser for icici
from typing import Any
import pandas as pd
import pdfplumber
from pathlib import Path

def parse(pdf_path: str) -> pd.DataFrame:
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"{pdf_path} not found")
    rows = None
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table and len(table) >= 2:
                rows = table
                break
    if not rows:
        return pd.DataFrame()
    header = [h.strip() if h else "" for h in rows[0]]
    data = [[cell.strip() if cell else "" for cell in r] for r in rows[1:]]
    df = pd.DataFrame(data, columns=header)
    df.columns = [c.strip() for c in df.columns]
    df = df.loc[:, df.columns.str.len() > 0]
    return df
