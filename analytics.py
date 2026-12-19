import pandas as pd


def prepare_data(df):
    columns = ["id", "date", "type", "category", "amount", "description"]

    if df is None or df.empty:
        return pd.DataFrame(columns=columns)

    df = df.copy()

    for col in columns:
        if col not in df.columns:
            df[col] = ""

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    df["type"] = df["type"].astype(str).str.lower().str.strip()
    df["category"] = df["category"].fillna("Other").astype(str)

    return df.dropna(subset=["date"])


def summarize(df, budget=0):
    df = prepare_data(df)

    income = df.loc[df["type"] == "income", "amount"].sum()
    expenses = df.loc[df["type"] == "expense", "amount"].sum()

    balance = income - expenses
    savings_rate = balance / income * 100 if income > 0 else 0

    return {
        "income": float(income),
        "expenses": float(expenses),
        "balance": float(balance),
        "savings_rate": float(savings_rate),
        "budget": float(budget),
        "budget_remaining": float(budget - expenses),
        "transaction_count": int(len(df))
    }


def category_totals(df):
    df = prepare_data(df)
    expenses = df[df["type"] == "expense"]

    if expenses.empty:
        return pd.DataFrame(columns=["category", "amount"])

    return expenses.groupby("category", as_index=False)["amount"].sum().sort_values(
        "amount", ascending=False
    )


def monthly_totals(df):
    df = prepare_data(df)

    if df.empty:
        return pd.DataFrame(columns=["month", "income", "expenses", "balance"])

    df["month"] = df["date"].dt.to_period("M").astype(str)

    result = df.pivot_table(
        index="month",
        columns="type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    ).reset_index()

    if "income" not in result.columns:
        result["income"] = 0

    if "expense" not in result.columns:
        result["expense"] = 0

    result = result.rename(columns={"expense": "expenses"})
    result["balance"] = result["income"] - result["expenses"]

    return result.sort_values("month")


def financial_health(summary):
    income = summary.get("income", 0)
    expenses = summary.get("expenses", 0)
    savings_rate = summary.get("savings_rate", 0)

    if income <= 0 and expenses > 0:
        return {
            "status": "Needs attention",
            "message": "You have expenses but no recorded income."
        }

    if income <= 0:
        return {
            "status": "Getting started",
            "message": "Add income and expenses to see your financial health."
        }

    if expenses > income:
        return {
            "status": "At risk",
            "message": "Your expenses are higher than your income."
        }

    if savings_rate >= 20:
        return {
            "status": "Healthy",
            "message": "You are saving at least 20% of your income."
        }

    return {
        "status": "Moderate",
        "message": "Try reducing expenses and increasing savings."
    }
