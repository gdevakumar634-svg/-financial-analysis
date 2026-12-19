
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from datetime import date
from uuid import uuid4

from financeai.storage import (
    ensure_files,
    load_transactions,
    save_transactions,
    load_settings,
    save_settings
)

from financeai.analytics import (
    summarize,
    category_totals,
    monthly_totals,
    financial_health
)

from financeai.ai import (
    ollama_status,
    ask_ollama
)

from financeai.ui import (
    inject_styles,
    hero
)


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="FinanceAI | Smart Money Manager",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

ensure_files()

# Load existing application styles first
inject_styles()


# =====================================================
# 2. FINAL INPUT VISIBILITY CSS
# =====================================================

st.markdown("""
<style>

/* ==========================================
   GLOBAL INPUT VISIBILITY
========================================== */

.stApp div[data-testid="stTextInput"] input,
.stApp div[data-testid="stNumberInput"] input,
.stApp div[data-testid="stDateInput"] input,
.stApp div[data-testid="stTextArea"] textarea,
.stApp [data-baseweb="input"] input,
.stApp [data-baseweb="textarea"] textarea {

    background-color: #ffffff !important;

    color: #172033 !important;

    -webkit-text-fill-color: #172033 !important;

    caret-color: #2563eb !important;

    font-size: 16px !important;

    font-weight: 600 !important;

    opacity: 1 !important;

    border-radius: 9px !important;

    transition: border-color 0.2s ease !important;
}

/* Number input */

.stApp div[data-testid="stNumberInput"] input {

    background: #ffffff !important;

    color: #172033 !important;

    -webkit-text-fill-color: #172033 !important;

    font-size: 16px !important;
}

/* Placeholder */

.stApp input::placeholder,
.stApp textarea::placeholder {

    color: #64748b !important;

    -webkit-text-fill-color: #64748b !important;

    opacity: 1 !important;

    font-weight: 400 !important;
}

/* Dropdown */

.stApp [data-baseweb="select"] > div {

    background: #ffffff !important;

    border-radius: 9px !important;
}

.stApp [data-baseweb="select"] span,
.stApp [data-baseweb="select"] div {

    color: #172033 !important;

    -webkit-text-fill-color: #172033 !important;
}

/* Dropdown options */

[data-baseweb="popover"] li,
[data-baseweb="menu"] li {

    background: #ffffff !important;

    color: #172033 !important;
}

/* Date picker */

.stApp div[data-testid="stDateInput"] input {

    background: #ffffff !important;

    color: #172033 !important;

    -webkit-text-fill-color: #172033 !important;
}

/* Input focus */

.stApp div[data-testid="stTextInput"] input:focus,
.stApp div[data-testid="stNumberInput"] input:focus,
.stApp div[data-testid="stDateInput"] input:focus,
.stApp div[data-testid="stTextArea"] textarea:focus {

    border: 1px solid #3b82f6 !important;

    outline: none !important;

    box-shadow:
        0 0 0 3px rgba(59,130,246,0.16) !important;
}

/* Number input buttons */

.stApp div[data-testid="stNumberInput"] button {

    color: #2563eb !important;

    background: #f1f5f9 !important;
}


/* ==========================================
   AI ASSISTANT CHAT INPUT
========================================== */

.stApp div[data-testid="stChatInput"] {

    background: #111c30 !important;

    border: 1px solid #568cff !important;

    border-radius: 14px !important;

    box-shadow:
        0 0 12px rgba(86,140,255,0.15) !important;

    transition:
        border-color 0.25s ease,
        box-shadow 0.25s ease !important;
}

.stApp div[data-testid="stChatInput"]:focus-within {

    border-color: #60a5fa !important;

    box-shadow:
        0 0 15px rgba(96,165,250,0.30) !important;
}

.stApp div[data-testid="stChatInput"] textarea,
.stApp div[data-testid="stChatInput"] [data-baseweb="textarea"] textarea {

    background: transparent !important;

    color: #ffffff !important;

    -webkit-text-fill-color: #ffffff !important;

    caret-color: #60a5fa !important;

    font-size: 15px !important;

    font-weight: 500 !important;

    opacity: 1 !important;
}

.stApp div[data-testid="stChatInput"] textarea::placeholder {

    color: #cbd5e1 !important;

    -webkit-text-fill-color: #cbd5e1 !important;

    opacity: 1 !important;
}

.stApp div[data-testid="stChatInput"] button {

    color: #ffffff !important;

    background:
        linear-gradient(135deg,#2563eb,#9333ea) !important;

    border-radius: 10px !important;
}


/* ==========================================
   LABEL VISIBILITY
========================================== */

.stApp div[data-testid="stWidgetLabel"] p,
.stApp label {

    font-weight: 600 !important;
}


/* ==========================================
   BUTTON ANIMATIONS
========================================== */

.stApp .stButton button,
.stApp .stFormSubmitButton button,
.stApp .stDownloadButton button {

    border-radius: 10px !important;

    transition: all 0.25s ease !important;
}

.stApp .stButton button:hover,
.stApp .stFormSubmitButton button:hover,
.stApp .stDownloadButton button:hover {

    transform: translateY(-2px);

    box-shadow:
        0 5px 15px rgba(59,130,246,0.20) !important;
}


/* ==========================================
   METRIC CARDS
========================================== */

.stApp div[data-testid="stMetric"] {

    padding: 12px !important;

    border-radius: 12px !important;

    background:
        rgba(25,39,60,0.85) !important;

    border:
        1px solid rgba(100,160,255,0.18) !important;

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease !important;
}

.stApp div[data-testid="stMetric"]:hover {

    transform: translateY(-3px);

    box-shadow:
        0 5px 18px rgba(50,120,255,0.15) !important;
}


/* ==========================================
   COMPACT CHARTS
========================================== */

.stApp div[data-testid="stPlotlyChart"] {

    width: 100% !important;

    max-width: 100% !important;

    border-radius: 12px !important;

    overflow: hidden !important;

    transition: transform 0.25s ease !important;
}

.stApp div[data-testid="stPlotlyChart"]:hover {

    transform: translateY(-2px);
}


/* ==========================================
   COMPACT CHAT MESSAGES
========================================== */

.stApp div[data-testid="stChatMessage"] {

    border-radius: 10px !important;

    padding: 8px 10px !important;

    margin-bottom: 6px !important;
}


/* ==========================================
   BACKGROUND ANIMATIONS
========================================== */

@keyframes financeFadeIn {

    from {

        opacity: 0;

        transform: translateY(8px);
    }

    to {

        opacity: 1;

        transform: translateY(0);
    }
}

.stApp div[data-testid="stMetric"],
.stApp div[data-testid="stPlotlyChart"] {

    animation: financeFadeIn 0.45s ease both;
}


/* ==========================================
   FOOTER
========================================== */

.finance-footer {

    text-align: center;

    padding: 20px;

    color: #94a3b8;

    font-size: 13px;
}


/* ==========================================
   MOBILE RESPONSIVE
========================================== */

@media(max-width:768px) {

    .stApp div[data-testid="stMetric"] {

        padding: 9px !important;
    }

    .stApp div[data-testid="stNumberInput"] input,
    .stApp div[data-testid="stTextInput"] input {

        font-size: 15px !important;
    }

    .stApp div[data-testid="stChatInput"] textarea {

        font-size: 14px !important;
    }
}


/* ==========================================
   ACCESSIBILITY
========================================== */

@media(prefers-reduced-motion:reduce) {

    *,
    *::before,
    *::after {

        animation-duration: 0.01ms !important;

        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. CONSTANTS
# =====================================================

INCOME_CATEGORIES = [
    "Salary",
    "Business Income",
    "Freelance",
    "Investment Income",
    "Other Income"
]

EXPENSE_CATEGORIES = [
    "Food",
    "Shopping",
    "Travel",
    "Rent",
    "Bills",
    "Education",
    "Health",
    "Entertainment",
    "Other"
]

MODEL_DEFAULT = "llama3.2:1b"


# =====================================================
# 4. MONEY FORMAT
# =====================================================

def money(value):

    try:

        return f"₹{float(value):,.2f}"

    except (ValueError, TypeError):

        return "₹0.00"


# =====================================================
# 5. LOAD TRANSACTIONS
# =====================================================

def get_transactions():

    df = load_transactions()

    if df is None or not isinstance(df, pd.DataFrame):

        return pd.DataFrame(columns=[
            "id",
            "date",
            "type",
            "category",
            "amount",
            "description"
        ])

    df = df.copy()

    df.columns = [
        str(c).strip().lower()
        for c in df.columns
    ]

    aliases = {
        "transaction_date": "date",
        "transaction_type": "type",
        "details": "description"
    }

    df = df.rename(columns=aliases)

    required = [
        "id",
        "date",
        "type",
        "category",
        "amount",
        "description"
    ]

    for column in required:

        if column not in df.columns:

            df[column] = ""

    df = df[required].copy()

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df["type"] = (
        df["type"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df["category"] = (
        df["category"]
        .fillna("Other")
        .astype(str)
    )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    ).fillna(0)

    df["description"] = (
        df["description"]
        .fillna("")
        .astype(str)
    )

    df["id"] = (
        df["id"]
        .fillna("")
        .astype(str)
    )

    missing_ids = df["id"].str.strip() == ""

    if missing_ids.any():

        df.loc[missing_ids, "id"] = [
            str(uuid4())
            for _ in range(missing_ids.sum())
        ]

    return df.dropna(
        subset=["date"]
    ).reset_index(drop=True)


def refresh_data():

    st.session_state.transactions = get_transactions()


# =====================================================
# 6. ADD TRANSACTION
# =====================================================

def add_transaction(
    transaction_type,
    amount,
    transaction_date,
    category,
    description
):

    if amount <= 0:

        raise ValueError(
            "Amount must be greater than zero."
        )

    current = get_transactions()

    new_row = pd.DataFrame([{

        "id": str(uuid4()),

        "date": pd.Timestamp(
            transaction_date
        ),

        "type": transaction_type.lower(),

        "category": category,

        "amount": float(amount),

        "description": description.strip()

    }])

    updated = pd.concat(
        [current, new_row],
        ignore_index=True
    )

    save_transactions(updated)

    refresh_data()


# =====================================================
# 7. TRANSACTION FORM
# =====================================================

def render_transaction_form(form_key):

    st.markdown("### 💰 Add New Transaction")

    st.caption(
        "Enter your actual income or expenses."
    )

    transaction_type = st.selectbox(
        "Transaction Type",
        ["income", "expense"],

        format_func=lambda x:
            "💚 Income" if x == "income"
            else "🧡 Expense",

        key=f"{form_key}_type"
    )

    categories = (
        INCOME_CATEGORIES
        if transaction_type == "income"
        else EXPENSE_CATEGORIES
    )

    with st.form(
        f"{form_key}_form",
        clear_on_submit=True
    ):

        col1, col2 = st.columns(2)

        with col1:

            amount = st.number_input(
                "Enter Amount (₹)",
                min_value=0.0,
                value=0.0,
                step=100.0,
                format="%.2f",
                key=f"{form_key}_amount"
            )

            transaction_date = st.date_input(
                "Transaction Date",
                value=date.today(),
                key=f"{form_key}_date"
            )

        with col2:

            category = st.selectbox(
                "Category",
                categories,
                key=f"{form_key}_category"
            )

            description = st.text_input(
                "Description",
                placeholder="Example: Monthly salary",
                key=f"{form_key}_description"
            )

        submitted = st.form_submit_button(
            "💾 Save Transaction",
            use_container_width=True
        )

        if submitted:

            if amount <= 0:

                st.error(
                    "Enter an amount greater than zero."
                )

            else:

                try:

                    add_transaction(
                        transaction_type,
                        amount,
                        transaction_date,
                        category,
                        description
                    )

                    st.success(
                        f"Saved successfully: {money(amount)}"
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Unable to save transaction: {error}"
                    )


# =====================================================
# 8. CHART DESIGN
# =====================================================

def chart_layout(fig, height=260):

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font_color="#e2e8f0",

        height=height,

        margin=dict(
            l=20,
            r=20,
            t=30,
            b=25
        ),

        transition_duration=500,

        hovermode="x unified"

    )

    return fig


# =====================================================
# 9. SETTINGS
# =====================================================

settings = load_settings()

if not isinstance(settings, dict):

    settings = {}

try:

    budget = float(
        settings.get("budget", 0) or 0
    )

except (ValueError, TypeError):

    budget = 0.0

model = settings.get(
    "model",
    MODEL_DEFAULT
)

df = get_transactions()

st.session_state.transactions = df.copy()


# =====================================================
# 10. SESSION STATE
# =====================================================

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []


# =====================================================
# 11. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <span>💎</span> FinanceAI
    </div>

    <p class="sidebar-description">
        Intelligent Personal Finance
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Transactions",
            "AI Assistant",
            "Settings"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### System Status")

    try:

        status = ollama_status(model)

        if (
            status.get("running")
            and status.get("model_ready")
        ):

            st.success("AI Connected")

        elif status.get("running"):

            st.warning("AI model not installed")

        else:

            st.error("AI Offline")

    except Exception as error:

        st.error("AI connection unavailable")

        st.caption(str(error))

    st.caption(
        "FinanceAI • Personal Finance Platform"
    )


# =====================================================
# 12. DASHBOARD
# =====================================================

if page == "Dashboard":

    hero()

    st.markdown("## Financial Overview")

    df = get_transactions()

    summary = summarize(df, budget)

    health = financial_health(summary)

    # METRICS

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "💚 Total Income",
        money(summary["income"])
    )

    c2.metric(
        "🧡 Total Expenses",
        money(summary["expenses"])
    )

    c3.metric(
        "💎 Net Balance",
        money(summary["balance"])
    )

    c4.metric(
        "📈 Savings Rate",
        f'{summary["savings_rate"]:.1f}%'
    )

    st.divider()

    # QUICK ADD

    st.subheader("⚡ Quick Add Money")

    render_transaction_form(
        "dashboard_quick_add"
    )

    st.divider()

    # FINANCIAL HEALTH

    st.subheader("💎 Financial Health")

    if isinstance(health, dict):

        health_status = health.get(
            "status",
            "Unknown"
        )

        health_message = health.get(
            "message",
            ""
        )

        if health_status == "Healthy":

            st.success(
                f"{health_status}: {health_message}"
            )

        elif health_status == "Critical":

            st.error(
                f"{health_status}: {health_message}"
            )

        else:

            st.info(
                f"{health_status}: {health_message}"
            )

    else:

        st.info(str(health))

    st.divider()

    # BUDGET

    st.subheader("🎯 Monthly Budget")

    if budget > 0:

        current_month = date.today().month

        current_year = date.today().year

        month_df = df[
            (df["date"].dt.month == current_month)
            & (df["date"].dt.year == current_year)
        ]

        monthly_expenses = month_df.loc[
            month_df["type"] == "expense",
            "amount"
        ].sum()

        percentage = monthly_expenses / budget

        st.progress(
            min(max(percentage, 0), 1)
        )

        b1, b2, b3 = st.columns(3)

        b1.metric(
            "Monthly Budget",
            money(budget)
        )

        b2.metric(
            "Spent This Month",
            money(monthly_expenses)
        )

        b3.metric(
            "Remaining",
            money(budget - monthly_expenses)
        )

        if percentage > 1:

            st.error("Monthly budget exceeded!")

        elif percentage >= 0.8:

            st.warning(
                "You are approaching your budget limit."
            )

        else:

            st.success(
                "Your monthly expenses are within budget."
            )

    else:

        st.info(
            "Set your monthly budget in Settings."
        )

    st.divider()

    # INCOME VS EXPENSE

    st.subheader("📊 Income vs Expenses")

    chart_data = pd.DataFrame({

        "Type": [
            "Income",
            "Expenses"
        ],

        "Amount": [
            summary["income"],
            summary["expenses"]
        ]

    })

    fig = px.bar(
        chart_data,
        x="Type",
        y="Amount",
        color="Type",
        text_auto=",.2f",

        color_discrete_map={
            "Income": "#22c55e",
            "Expenses": "#f97316"
        }
    )

    fig.update_traces(
        textposition="outside"
    )

    fig = chart_layout(fig, 260)

    fig.update_layout(
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )

    # MONTHLY AND CATEGORY CHARTS

    left, right = st.columns(2)

    with left:

        st.subheader("📈 Monthly Cash Flow")

        monthly = monthly_totals(df)

        if (
            isinstance(monthly, pd.DataFrame)
            and not monthly.empty
        ):

            monthly_fig = go.Figure()

            monthly_fig.add_trace(
                go.Scatter(
                    x=monthly["month"],
                    y=monthly["income"],
                    name="Income",
                    mode="lines+markers",
                    line=dict(
                        width=2,
                        color="#22c55e"
                    ),
                    marker=dict(size=5)
                )
            )

            monthly_fig.add_trace(
                go.Scatter(
                    x=monthly["month"],
                    y=monthly["expenses"],
                    name="Expenses",
                    mode="lines+markers",
                    line=dict(
                        width=2,
                        color="#f97316"
                    ),
                    marker=dict(size=5)
                )
            )

            monthly_fig = chart_layout(
                monthly_fig,
                260
            )

            monthly_fig.update_layout(
                legend=dict(
                    orientation="h",
                    y=1.12
                )
            )

            st.plotly_chart(
                monthly_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:

            st.info(
                "Add transactions to generate monthly charts."
            )

    with right:

        st.subheader("🍩 Expense Categories")

        categories = category_totals(df)

        if (
            isinstance(categories, pd.DataFrame)
            and not categories.empty
        ):

            category_fig = px.pie(
                categories,
                names="category",
                values="amount",
                hole=0.65,
                color_discrete_sequence=(
                    px.colors.qualitative.Set2
                )
            )

            category_fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            category_fig = chart_layout(
                category_fig,
                260
            )

            category_fig.update_layout(
                legend=dict(
                    orientation="h",
                    y=-0.1
                )
            )

            st.plotly_chart(
                category_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:

            st.info(
                "Add expenses to see category breakdown."
            )

    st.divider()

    # RECENT TRANSACTIONS

    st.subheader("🧾 Recent Transactions")

    if not df.empty:

        recent = df.sort_values(
            "date",
            ascending=False
        ).head(10).copy()

        recent["date"] = (
            recent["date"].dt.strftime("%d-%m-%Y")
        )

        recent["amount"] = (
            recent["amount"].apply(money)
        )

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Your transaction list is empty. Add your first transaction!"
        )


# =====================================================
# 13. TRANSACTIONS PAGE
# =====================================================

elif page == "Transactions":

    hero()

    st.title("💰 Transaction Management")

    render_transaction_form(
        "transactions_page"
    )

    st.divider()

    st.subheader("📋 Transaction History")

    df = get_transactions()

    if not df.empty:

        display_df = df.sort_values(
            "date",
            ascending=False
        ).copy()

        display_df["date"] = (
            display_df["date"].dt.strftime("%d-%m-%Y")
        )

        display_df["amount"] = (
            display_df["amount"].apply(money)
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            "financeai_transactions.csv",
            "text/csv"
        )

        st.divider()

        st.subheader("🗑️ Delete Transaction")

        selected_id = st.selectbox(
            "Choose transaction",
            df["id"].astype(str).tolist(),

            format_func=lambda x: (
                f"{df.loc[df['id'].astype(str) == x, 'type'].iloc[0].title()} | "
                f"{money(df.loc[df['id'].astype(str) == x, 'amount'].iloc[0])} | "
                f"{x[:8]}"
            ),

            key="delete_transaction_select"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this transaction."
        )

        if st.button(
            "🗑️ Delete Selected Transaction",
            disabled=not confirm_delete
        ):

            updated = df[
                df["id"].astype(str) != selected_id
            ].copy()

            save_transactions(updated)

            st.success(
                "Transaction deleted successfully."
            )

            st.rerun()

    else:

        st.info(
            "No transactions available."
        )


# =====================================================
# 14. AI ASSISTANT
# =====================================================

elif page == "AI Assistant":

    hero()

    st.title("🤖 FinanceAI Personal Assistant")

    model = settings.get(
        "model",
        MODEL_DEFAULT
    )

    # OLLAMA STATUS

    try:

        status = ollama_status(model)

    except Exception as error:

        status = {
            "running": False,
            "model_ready": False
        }

        st.error(
            f"AI connection error: {error}"
        )

    if (
        status.get("running")
        and status.get("model_ready")
    ):

        st.success(
            f"Connected to Ollama: {model}"
        )

    elif status.get("running"):

        st.warning(
            f"Model missing. Run: ollama pull {model}"
        )

    else:

        st.error(
            "Ollama is offline. Start Ollama first."
        )

    # FINANCIAL CONTEXT

    df = get_transactions()

    summary = summarize(df, budget)

    context = f"""
You are FinanceAI, a personal financial assistant.

Use the user's actual financial information.

All currency values are Indian Rupees.

TOTAL INCOME: {money(summary['income'])}

TOTAL EXPENSES: {money(summary['expenses'])}

NET BALANCE: {money(summary['balance'])}

SAVINGS RATE: {summary['savings_rate']:.2f}%

MONTHLY BUDGET: {money(budget)}

TRANSACTIONS:

{df.to_string(index=False) if not df.empty else "No transactions available."}

Instructions:

1. Never invent transaction details.
2. Give practical financial suggestions.
3. Explain calculations clearly.
4. Use Indian Rupees.
5. Keep answers simple and understandable.
6. If data is unavailable, explain that.
7. Do not claim guaranteed financial returns.
"""

    # DISPLAY CHAT HISTORY

    for msg in st.session_state.chat_history:

        with st.chat_message(msg["role"]):

            st.markdown(msg["content"])

    # CHAT INPUT

    question = st.chat_input(
        "Ask about income, expenses, savings or budget...",
        key="finance_chat"
    )

    if question:

        st.session_state.chat_history.append({

            "role": "user",
            "content": question

        })

        with st.chat_message("user"):

            st.markdown(question)

        answer = ""

        with st.chat_message("assistant"):

            with st.spinner(
                "🤖 FinanceAI is thinking..."
            ):

                if not status.get("running"):

                    answer = (
                        "Ollama is offline. Start Ollama "
                        "and try again."
                    )

                elif not status.get("model_ready"):

                    answer = (
                        f"Model {model} is not installed.\n\n"
                        f"Run `ollama pull {model}` "
                        "in PowerShell."
                    )

                else:

                    try:

                        answer = ask_ollama(
                            question,
                            context,
                            model
                        )

                        if (
                            not answer
                            or not str(answer).strip()
                        ):

                            answer = (
                                "AI returned an empty response. "
                                "Please try again."
                            )

                        answer = str(answer)

                    except Exception as error:

                        answer = (
                            "AI response failed.\n\n"
                            f"Error: {error}\n\n"
                            "Check Ollama and your model installation."
                        )

            st.markdown(answer)

        st.session_state.chat_history.append({

            "role": "assistant",
            "content": answer

        })

    st.divider()

    if st.button(
        "🗑️ Clear Chat History"
    ):

        st.session_state.chat_history = []

        st.rerun()


# =====================================================
# 15. SETTINGS PAGE
# =====================================================

elif page == "Settings":

    hero()

    st.title("⚙️ Application Settings")

    st.subheader("💰 Monthly Budget")

    new_budget = st.number_input(
        "Set Your Monthly Budget (₹)",
        min_value=0.0,
        value=float(settings.get("budget", 0) or 0),
        step=500.0,
        format="%.2f",
        key="settings_budget"
    )

    st.divider()

    st.subheader("🤖 AI Configuration")

    new_model = st.text_input(
        "Ollama Model",
        value=settings.get(
            "model",
            MODEL_DEFAULT
        ),
        key="settings_model"
    )

    if st.button(
        "💾 Save Settings",
        use_container_width=True
    ):

        if not new_model.strip():

            st.error(
                "Please enter a valid Ollama model name."
            )

        else:

            settings["budget"] = float(new_budget)

            settings["model"] = new_model.strip()

            save_settings(settings)

            st.success(
                "Settings saved successfully!"
            )

            st.rerun()

    st.divider()

    st.subheader("📊 Application Information")

    st.write("Application: FinanceAI")

    st.write("Framework: Streamlit")

    st.write("AI Engine: Ollama")

    st.write(f"AI Model: {model}")

    st.write("Database: Local CSV Storage")

    st.caption(
        "Your financial transactions are saved locally."
    )

    st.divider()

    st.subheader("📥 Export Your Financial Data")

    export_df = get_transactions()

    st.download_button(
        "Download All Transactions",
        export_df.to_csv(index=False).encode("utf-8"),
        "financeai_backup.csv",
        "text/csv"
    )


# =====================================================
# 16. FOOTER
# =====================================================

st.markdown("""
<div class="finance-footer">

    💎 FinanceAI — Intelligent Personal Finance Platform

    <br>

    Built with Python, Streamlit, Plotly and Ollama

</div>
""", unsafe_allow_html=True)
