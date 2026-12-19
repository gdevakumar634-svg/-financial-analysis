
import json
from pathlib import Path

import pandas as pd


# Save all data inside financeai/data/
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

TRANSACTIONS_FILE = DATA_DIR / "transactions.csv"
SETTINGS_FILE = DATA_DIR / "settings.json"

COLUMNS = [
    "id",
    "date",
    "type",
    "category",
    "amount",
    "description"
]


def ensure_files():
    """Create data folder and files if they do not exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not TRANSACTIONS_FILE.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(
            TRANSACTIONS_FILE,
            index=False
        )

    if not SETTINGS_FILE.exists():
        save_settings({
            "budget": 0,
            "model": "llama3.2:1b",
            "currency": "₹"
        })


def load_transactions():
    """Load saved transactions."""
    ensure_files()

    try:
        df = pd.read_csv(TRANSACTIONS_FILE)

        for column in COLUMNS:
            if column not in df.columns:
                df[column] = ""

        df["amount"] = pd.to_numeric(
            df["amount"], errors="coerce"
        ).fillna(0)

        return df[COLUMNS]

    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        return pd.DataFrame(columns=COLUMNS)


def save_transactions(df):
    """Save transactions permanently."""
    ensure_files()

    for column in COLUMNS:
        if column not in df.columns:
            df[column] = ""

    df[COLUMNS].to_csv(
        TRANSACTIONS_FILE,
        index=False
    )


def load_settings():
    """Load application settings."""
    ensure_files()

    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
            settings = json.load(file)

        return settings

    except (json.JSONDecodeError, OSError):
        return {
            "budget": 0,
            "model": "llama3.2:1b",
            "currency": "₹"
        }


def save_settings(settings):
    """Save application settings."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=4)
