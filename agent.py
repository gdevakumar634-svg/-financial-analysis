
from financeai.llm import ask_financial_ai
from financeai.data import calculate_summary


def generate_financial_advice(df, question):
    """
    Generate AI advice using transaction data.
    """

    summary = calculate_summary(df)

    context = f"""
    Total Income: Rs. {summary['income']}
    Total Expenses: Rs. {summary['expenses']}
    Savings: Rs. {summary['savings']}
    Savings Rate: {summary['savings_rate']:.2f}%
    """

    answer = ask_financial_ai(
        question,
        financial_context=context
    )

    return answer
