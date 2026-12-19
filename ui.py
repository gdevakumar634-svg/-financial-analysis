
import streamlit as st


def inject_styles():

    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    /* MAIN BACKGROUND */

    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(16,185,129,.13), transparent 32%),
            radial-gradient(circle at 90% 85%, rgba(34,211,238,.10), transparent 35%),
            radial-gradient(circle at 50% 50%, #101827, #070b14 75%);
        color: #f8fafc;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1450px;
        padding: 2rem 2rem 4rem;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b1720, #081019);
        border-right: 1px solid rgba(74,222,128,.20);
    }

    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }

    .sidebar-brand {
        font-size: 28px;
        font-weight: 900;
        color: #4ade80 !important;
        padding-top: 20px;
        text-shadow: 0 0 18px rgba(74,222,128,.45);
    }

    .sidebar-brand span {
        font-size: 30px;
    }

    .sidebar-description {
        color: #94a3b8 !important;
        font-size: 13px;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 12px;
        border-radius: 12px;
        transition: all .3s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: rgba(74,222,128,.12);
        transform: translateX(5px);
        box-shadow: 0 0 15px rgba(74,222,128,.08);
    }

    /* HERO */

    .hero {
        position: relative;
        overflow: hidden;
        padding: 42px;
        border-radius: 24px;
        background: linear-gradient(
            120deg,
            #064e3b,
            #065f46,
            #0e7490,
            #164e63
        );
        background-size: 300% 300%;
        animation:
            gradientMove 9s ease infinite,
            fadeUp .8s ease both;
        border: 1px solid rgba(74,222,128,.35);
        box-shadow:
            0 15px 50px rgba(16,185,129,.13),
            inset 0 0 25px rgba(255,255,255,.025);
        margin-bottom: 30px;
    }

    .hero::before {
        content: "";
        position: absolute;
        width: 250px;
        height: 250px;
        right: -70px;
        top: -120px;
        border-radius: 50%;
        background: rgba(74,222,128,.18);
        filter: blur(35px);
        animation: floatingGlow 5s ease-in-out infinite alternate;
    }

    .hero h1 {
        position: relative;
        font-size: 44px;
        color: white !important;
        font-weight: 900;
        margin: 0;
        text-shadow: 0 0 25px rgba(74,222,128,.35);
    }

    .hero p {
        position: relative;
        color: #d1fae5 !important;
        font-size: 15px;
        margin-top: 12px;
    }

    /* METRIC CARDS */

    [data-testid="stMetric"] {
        position: relative;
        overflow: hidden;
        background: linear-gradient(145deg, #142b28, #101c27);
        border: 1px solid rgba(74,222,128,.22);
        padding: 23px;
        border-radius: 19px;
        transition: all .35s ease;
        animation: fadeUp .7s ease both;
        box-shadow:
            0 8px 25px rgba(0,0,0,.20),
            inset 0 0 15px rgba(74,222,128,.025);
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-7px) scale(1.015);
        border-color: #4ade80;
        box-shadow:
            0 10px 35px rgba(74,222,128,.14),
            0 0 15px rgba(74,222,128,.10);
    }

    [data-testid="stMetricLabel"] {
        color: #a7f3d0 !important;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 900;
        text-shadow: 0 0 12px rgba(74,222,128,.15);
    }

    [data-testid="stMetricDelta"] {
        color: #4ade80 !important;
    }

    /* INPUT FIELDS - FIXED */

    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        color: #cbd5e1 !important;
    }

    /* Text, number, date and textarea backgrounds */

    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div {
        background-color: #ffffff !important;
        border: 1px solid #94a3b8 !important;
        border-radius: 12px !important;
        transition: all .25s ease;
    }

    /* Typed text - DARK COLOR */

    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea {
        background-color: transparent !important;
        color: #172033 !important;
        -webkit-text-fill-color: #172033 !important;
        caret-color: #059669 !important;
        opacity: 1 !important;
    }

    /* Placeholder */

    div[data-baseweb="input"] input::placeholder,
    div[data-baseweb="textarea"] textarea::placeholder {
        color: #64748b !important;
        -webkit-text-fill-color: #64748b !important;
        opacity: 1 !important;
    }

    /* Select box */

    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1px solid #94a3b8 !important;
        border-radius: 12px !important;
    }

    div[data-baseweb="select"] input {
        color: #172033 !important;
        -webkit-text-fill-color: #172033 !important;
    }

    div[data-baseweb="select"] span {
        color: #172033 !important;
    }

    /* Focus effect */

    div[data-baseweb="input"] > div:focus-within,
    div[data-baseweb="textarea"] > div:focus-within,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #059669 !important;
        box-shadow: 0 0 0 3px rgba(5,150,105,.15) !important;
    }

    /* Dropdown menu */

    div[data-baseweb="popover"],
    div[data-baseweb="menu"] {
        background-color: #ffffff !important;
    }

    div[data-baseweb="menu"] * {
        color: #172033 !important;
    }

    /* AI CHAT INPUT - WHITE TEXT ON DARK */

    [data-testid="stChatInput"] {
        background: #101e28 !important;
        border: 1px solid rgba(74,222,128,.35) !important;
        border-radius: 17px !important;
        box-shadow:
            0 8px 25px rgba(0,0,0,.25),
            0 0 12px rgba(74,222,128,.05);
        transition: all .3s ease;
    }

    [data-testid="stChatInput"] textarea {
        background: transparent !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        caret-color: #4ade80 !important;
        font-size: 15px !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #94a3b8 !important;
        -webkit-text-fill-color: #94a3b8 !important;
        opacity: 1 !important;
    }

    [data-testid="stChatInput"]:focus-within {
        border-color: #4ade80 !important;
        box-shadow:
            0 0 0 3px rgba(74,222,128,.12),
            0 0 22px rgba(74,222,128,.12) !important;
    }

    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #059669, #22c55e) !important;
        color: white !important;
        border-radius: 10px !important;
    }

    /* BUTTONS */

    div.stButton > button,
    div.stFormSubmitButton > button,
    div.stDownloadButton > button {
        background: linear-gradient(
            110deg,
            #047857,
            #16a34a,
            #0891b2
        ) !important;
        color: white !important;
        border: 1px solid rgba(74,222,128,.3) !important;
        border-radius: 12px !important;
        font-weight: 700;
        transition: all .3s ease;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover,
    div.stDownloadButton > button:hover {
        transform: translateY(-3px);
        box-shadow:
            0 8px 25px rgba(34,197,94,.25),
            0 0 15px rgba(74,222,128,.12);
    }

    /* FORMS */

    [data-testid="stForm"] {
        background: rgba(17,34,48,.85);
        padding: 25px;
        border: 1px solid rgba(74,222,128,.2);
        border-radius: 19px;
    }

    /* CHARTS */

    [data-testid="stPlotlyChart"],
    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"] {
        background: linear-gradient(145deg, #101e28, #0c1721);
        border: 1px solid rgba(74,222,128,.2);
        border-radius: 17px;
        padding: 10px;
        animation: fadeUp .8s ease both;
        transition: all .3s ease;
    }

    [data-testid="stPlotlyChart"]:hover {
        border-color: rgba(74,222,128,.5);
        box-shadow: 0 0 20px rgba(74,222,128,.07);
    }

    /* TABLES */

    [data-testid="stDataFrame"] {
        border: 1px solid rgba(74,222,128,.22);
        border-radius: 14px;
        overflow: hidden;
    }

    /* CHAT MESSAGES */

    [data-testid="stChatMessage"] {
        background: rgba(17,32,43,.9);
        border: 1px solid rgba(74,222,128,.15);
        border-radius: 15px;
        padding: 14px;
        margin-bottom: 12px;
        animation: fadeUp .4s ease both;
        transition: border-color .25s ease;
    }

    [data-testid="stChatMessage"]:hover {
        border-color: rgba(74,222,128,.4);
    }

    /* PROGRESS BAR */

    [data-testid="stProgress"] > div > div {
        background: #172b2b !important;
        border-radius: 20px;
    }

    [data-testid="stProgress"] > div > div > div {
        background: linear-gradient(90deg, #059669, #4ade80, #22d3ee) !important;
        border-radius: 20px;
        box-shadow: 0 0 12px rgba(74,222,128,.35);
    }

    /* ALERTS */

    [data-testid="stAlert"] {
        border-radius: 13px;
        border: 1px solid rgba(74,222,128,.15);
    }

    /* FOOTER */

    .finance-footer {
        text-align: center;
        color: #94a3b8;
        padding: 25px;
        margin-top: 35px;
        border-top: 1px solid rgba(74,222,128,.2);
        font-size: 12px;
    }

    /* ANIMATIONS */

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(18px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes gradientMove {
        0% {
            background-position: 0% 50%;
        }
        50% {
            background-position: 100% 50%;
        }
        100% {
            background-position: 0% 50%;
        }
    }

    @keyframes floatingGlow {
        from {
            transform: translateY(0) scale(1);
            opacity: .5;
        }
        to {
            transform: translateY(35px) scale(1.3);
            opacity: .9;
        }
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
        width: 7px;
        height: 7px;
    }

    ::-webkit-scrollbar-track {
        background: #081019;
    }

    ::-webkit-scrollbar-thumb {
        background: #166534;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #4ade80;
    }

    /* ACCESSIBILITY */

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation: none !important;
            transition: none !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)


def hero():
    st.markdown("""
    <div class="hero">
        <h1>💎 FinanceAI</h1>
        <p>
            Your intelligent financial companion.
            Track money, understand spending and make smarter decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)
