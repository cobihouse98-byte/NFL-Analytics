
from pathlib import Path
import polars as pl


# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the 2025 NFL dataset
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "player_stats_2025.parquet"


def explore_dataset():
    """Explore the structure and quality of NFL player statistics."""

    print("\nNFL ANALYTICS - DATA EXPLORATION")
    print("=" * 50)

    # Load dataset
    df = pl.read_parquet(DATA_PATH)

    # Basic dataset information
    print(f"\nRows: {df.height:,}")
    print(f"Columns: {df.width}")

    # Display column names
    print("\nDATASET COLUMNS")
    print("-" * 50)

    for column in df.columns:
        print(column)

    # Display data types
    print("\nDATA TYPES")
    print("-" * 50)
    print(df.schema)

    # Check missing values
    print("\nMISSING VALUES")
    print("-" * 50)

    missing = df.null_count()

    for column in df.columns:
        count = missing[column][0]
        if count > 0:
            print(f"{column}: {count:,}")

    # Summary statistics for numeric columns
    print("\nNUMERIC STATISTICAL SUMMARY")
    print("-" * 50)
    print(df.describe())

    # Display sample records
    print("\nSAMPLE RECORDS")
    print("-" * 50)
    print(df.head(5))


if __name__ == "__main__":
    explore_dataset()
