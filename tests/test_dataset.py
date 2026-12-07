from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "telco_customer_churn_cleaned.csv"
)


def test_dataset_exists():
    assert DATA_PATH.exists()


def test_dataset_has_expected_rows():
    df = pd.read_csv(DATA_PATH)
    assert len(df) == 7043


def test_dataset_has_required_columns():
    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "customerID",
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
        "Churn"
    ]

    for column in required_columns:
        assert column in df.columns