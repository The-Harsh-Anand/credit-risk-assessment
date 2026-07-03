from pathlib import Path
import sys
import pandas as pd

from src.data.loader import load_data


def create_sample_dataset(
    input_path: Path,
    output_path: Path,
    sample_size: int = 5000,
    chunksize: int = 100000,
    random_state: int = 42,
) -> None:
    """
    Create a representative random sample from a large CSV dataset.

    Parameters
    ----------
    input_path : Path
        Path to the original CSV file.

    output_path : Path
        Path where the sampled CSV will be saved.

    sample_size : int
        Number of rows to sample from each chunk.

    chunksize : int
        Number of rows to read at once.

    random_state : int
        Random seed for reproducibility.
    """

    sampled_chunks = []

    print("Creating sampled dataset...\n")

    total_rows = 0
    sampled_rows = 0

    for i, chunk in enumerate(load_data(input_path, chunksize=chunksize), start=1):
        total_rows += len(chunk)

        sample = chunk.sample(n=min(sample_size, len(chunk)), random_state=random_state)

        sampled_rows += len(sample)

        sampled_chunks.append(sample)

        print(
            f"Chunk {i:02d} | "
            f"Rows Read: {len(chunk):>7} | "
            f"Rows Sampled: {len(sample):>6}"
        )

    sampled_df = pd.concat(sampled_chunks, ignore_index=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    sampled_df.to_csv(output_path, index=False)

    print("\nDone!")
    print(f"Total Rows Read     : {total_rows:,}")
    print(f"Total Rows Sampled  : {sampled_rows:,}")
    print(f"Saved to            : {output_path}")
