"""Create a reproducible CSV development sample from daily pickle files."""

import argparse
from pathlib import Path

import pandas as pd


def create_sample(input_directory: str | Path, output_path: str | Path, rows: int) -> pd.DataFrame:
    """Create a deterministic sample without loading the full dataset at once."""

    source = Path(input_directory)
    files = sorted(source.glob("*.pkl"))
    if not files:
        raise ValueError(f"No .pkl transaction files found in {source}")

    batches = []
    rows_collected = 0
    for file in files:
        batch = pd.read_pickle(file)
        batches.append(batch)
        rows_collected += len(batch)
        if rows_collected >= rows:
            break

    available = pd.concat(batches, ignore_index=True)
    if len(available) < rows:
        raise ValueError(f"Requested {rows} rows but only found {len(available)}")

    sample = available.sample(n=rows, random_state=42).sort_values("TX_DATETIME")
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    sample.to_csv(destination, index=False)
    return sample


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_directory", type=Path)
    parser.add_argument("output_path", type=Path)
    parser.add_argument("--rows", type=int, default=20_000)
    args = parser.parse_args()
    result = create_sample(args.input_directory, args.output_path, args.rows)
    print(f"Created {len(result)} rows at {args.output_path}")


if __name__ == "__main__":
    main()
