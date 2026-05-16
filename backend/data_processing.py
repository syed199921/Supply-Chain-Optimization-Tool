import os
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "raw_data", "supply_chain_dataset1.csv")


def load_dataset():
    """Load the core supply chain dataset."""
    return pd.read_csv(DATA_PATH)


def summarize_dataset(df):
    """Return a small summary for dashboard or API use."""
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
    }
