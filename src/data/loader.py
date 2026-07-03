import pandas as pd
from pathlib import Path
from typing import Iterator


def load_data(file_path: Path, chunksize: int = 100000) -> Iterator[pd.DataFrame]:
    """
    Load data from a CSV file.

    Args:
        file_path (Path): The path to the CSV file.
        chunksize (int): Number of rows per chunk.

    Returns:
        Iterator[pd.DataFrame]: An iterator over the loaded data chunks.
    """
    return pd.read_csv(file_path, chunksize=chunksize)
