
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


CATEGORIES = [
    "Food",
    "Shopping",
    "Travel",
    "Bills",
    "Education",
    "Healthcare",
    "Entertainment"
]


def get_financial_data(seed=42):
    """Generate consistent sample financial transactions."""

    rng = np.random.default_rng(seed)

    descriptions = {
        "Food": ["Restaurant", "Groceries", "Food Delivery"],
        "Shopping": ["Clothing", "Electronics", "Accessories"],
        "Travel": ["Bus Ticket", "Fuel", "Cab"],
        "Bills": ["Electricity Bill", "Internet Bill", "Rent"],
        "Education": ["Course Fee", "Books", "Online Learning"],
        "Healthcare": ["Medical Checkup", "Medicine", "Hospital"],
        "Entertainment": ["Movie", "Subscription", "Gaming"]
    }

    transactions = []

    today = datetime.today().replace(
        hour=0, minute=0, second=0, microsecond=0
    )

    for i in range(90):

        date = today - timedelta(days=i)

        # Generate realistic transaction distribution
        transaction_type = (
            "Income" if i % 15 == 0 else "Expense"
        )

        category = (
            "Bills" if transaction_type == "Income"
            else rng.choice(CATEGORIES)
        )

        if transaction_type == "Income":
            description = "Salary"
            amount = int(rng.integers(25000, 50001))
        else:
            description = rng.choice(descriptions[category])
            amount = int(rng.integers(200, 5001))

        transactions.append({
            "Date": date,
            "Category": category,
            "Type": transaction_type,
            "Amount": amount,
            "Description": description
        })

    df = pd.DataFrame(transactions)

    return df.sort_values("Date").reset_index(drop=True)


def calculate_summary(df):
    """Calculate financial summary safely."""

    if df.empty:
        return {
            "income": 0,
            "expenses": 0,
            "savings": 0,
            "savings_rate": 0
        }

    required = {"Type", "Amount"}

    if not required.issubset(df.columns):
        raise ValueError("Missing required transaction columns.")

    amounts = pd.to_numeric(df["Amount"], errors="coerce")

    if amounts.isna().any() or (amounts < 0).any():
        raise ValueError("Transaction amounts must be valid and non-negative.")

    income = amounts[df["Type"] == "Income"].sum()
    expenses = amounts[df["Type"] == "Expense"].sum()

    savings = income - expenses

    savings_rate = (
        savings / income * 100 if income > 0 else 0
    )

    return {
        "income": income,
        "expenses": expenses,
        "savings": savings,
        "savings_rate": savings_rate
    }
