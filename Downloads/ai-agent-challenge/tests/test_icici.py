# tests/test_icici.py
import pandas as pd
from custom_parsers.icici_parser import parse
from pathlib import Path

def test_icici_matches_expected():
    # Use relative paths only
    data_dir = Path("data/icici")
    expected_csv = data_dir / "icici_expected.csv"
    pdf_file = data_dir / "icici_sample.pdf"

    # Read expected CSV
    expected = pd.read_csv(expected_csv)

    # Parse PDF
    out = parse(str(pdf_file))

    # Strip whitespace from string columns
    for col in out.select_dtypes(include='object').columns:
        out[col] = out[col].str.strip()
    for col in expected.select_dtypes(include='object').columns:
        expected[col] = expected[col].str.strip()

    # Match column order
    out = out[expected.columns]

    # Convert numeric columns to match expected
    for col in expected.select_dtypes(include=['int64', 'float64']).columns:
        out[col] = pd.to_numeric(out[col], errors='coerce')
        expected[col] = pd.to_numeric(expected[col], errors='coerce')

    # Compare DataFrames and print differences
    diff = out.compare(expected)
    if not diff.empty:
        print("\nDifferences found between parsed PDF and expected CSV:")
        print(diff)

    # Final strict assertion
    assert out.equals(expected), (
        f"Parsed DataFrame does not equal expected. "
        f"Output shape: {out.shape}, Expected shape: {expected.shape}"
    )
