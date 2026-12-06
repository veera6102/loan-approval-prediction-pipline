
import pandas as pd

from config import DATASET_PATH


def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    print("\nDataset loaded successfully")
    print("Dataset shape:", df.shape)

    return df
