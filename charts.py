
import plotly.express as px


def create_expense_chart(df):

    expenses = df[df["Type"] == "Expense"]

    category_data = (
        expenses.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        category_data,
        names="Category",
        values="Amount",
        hole=0.55,
        title="Expense Breakdown"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111827",
        font_color="white"
    )

    return fig


def create_cashflow_chart(df):

    daily = (
        df.groupby(["Date", "Type"])["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        daily,
        x="Date",
        y="Amount",
        color="Type",
        markers=True,
        title="Cash Flow Analysis"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111827",
        font_color="white"
    )

    return fig
