import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="BEL FinPulse", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

NAVY = "#0B1220"
PANEL = "#111C2E"
TEAL = "#21C7A8"
BLUE = "#5B8DEF"
MUTED = "#9AAAC0"

st.markdown("""
<style>
.stApp {background:#0B1220 !important; color:#EAF0F8 !important;}
.block-container {padding-top:1.5rem; padding-bottom:2rem;}
[data-testid="stSidebar"] {background:#101B2B !important;}
[data-testid="stSidebar"] [data-testid="stMarkdown"],
[data-testid="stSidebar"] [data-testid="stMarkdown"] *,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] *,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label *,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {color:#EAF0F8 !important;}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"],
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] * {color:#B9C8DA !important;}
h1,h2,h3 {color:#F3F7FC !important;}
p, li {color:#EAF0F8;}
div[data-testid="stMetric"] {background:#111C2E !important; border:1px solid #26364D; padding:16px; border-radius:12px;}
div[data-testid="stMetricLabel"], div[data-testid="stMetricLabel"] *, div[data-testid="stMetric"] label {color:#C4D1E0 !important;}
div[data-testid="stMetricValue"], div[data-testid="stMetricValue"] * {color:#FFFFFF !important;}
.stCaption, [data-testid="stCaptionContainer"], small {color:#AFC0D4 !important;}
.stTabs [data-baseweb="tab"] {color:#DCE6F2 !important;}
[data-testid="stAlert"] {border-radius:10px;}
[data-testid="stAlert"] p, [data-testid="stAlert"] span {color:#17304F !important;}
.stSelectbox label, .stMultiSelect label, .stSlider label {color:#DCE6F2 !important;}
</style>
""", unsafe_allow_html=True)

DATA_FILE = Path(__file__).parent / "BEL_Master_Data.xlsx"

@st.cache_data
def load_data():
    data = pd.read_excel(DATA_FILE, sheet_name="Financial Data")
    data = data.set_index("Financial Year")
    return data

df = load_data()
years = list(df.index)

# Sidebar navigation and global financial-year range filter
st.sidebar.markdown("# 🛡️ BEL FinPulse")
st.sidebar.caption("Financial Performance & Risk Dashboard")
page = st.sidebar.radio("NAVIGATION", [
    "1. Company Brief", "2. Summary Cockpit", "3. 10-Year Performance",
    "4. Profitability & Health", "5. Balance Sheet & Cash Flow",
    "6. Red Flag Check", "7. Forecast Studio", "8. Source Register"
])
st.sidebar.divider()
st.sidebar.markdown("### 📅 Financial Year Range")
selected_range = st.sidebar.select_slider(
    "Select year range",
    options=years,
    value=(years[0], years[-1]),
    help="Choose the starting and ending financial year. Dashboard charts, tables and headline metrics will update."
)
start_year, end_year = selected_range
filtered_df = df.loc[start_year:end_year].copy()
if filtered_df.empty:
    filtered_df = df.copy()
latest = filtered_df.iloc[-1]
previous = filtered_df.iloc[-2] if len(filtered_df) > 1 else None
st.sidebar.caption(f"Showing: {start_year} to {end_year}")
st.sidebar.caption("Historical data: Screener consolidated export | ₹ crore")
st.sidebar.caption("Academic analysis only — not investment advice.")


def fmt_cr(v):
    return "—" if pd.isna(v) else f"₹{v:,.0f} Cr"


def fmt_pct(v):
    return "—" if pd.isna(v) else f"{v:,.1f}%"


def chart_line(frame, y, title, y_title="₹ crore"):
    fig = px.line(frame, x="Financial Year", y=y, markers=True, title=title)
    fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL,
                      font_color="#EAF0F8", yaxis_title=y_title, xaxis_title="")
    return fig

st.title("Bharat Electronics Limited")
st.caption(f"BEL · NSE: BEL · Financial analysis dashboard · {start_year} to {end_year}")
st.markdown("---")

if page == "1. Company Brief":
    st.subheader("Company Brief")
    a, b = st.columns([1.6, 1])
    with a:
        st.markdown("""
        **Bharat Electronics Limited (BEL)** is a Government of India enterprise operating in the
        defence and professional electronics space. This dashboard reviews consolidated financial
        information and highlights operating performance, balance-sheet trends, cash generation
        and selected warning indicators.
        **Purpose:** academic financial analysis, not an investment recommendation.
        """)
        st.info(f"Data scope selected: {start_year} to {end_year}. Amounts are in ₹ crore as presented in the uploaded Screener export.")
    with b:
        st.metric("Latest selected year", str(filtered_df.index[-1]))
        st.metric("Revenue from operations", fmt_cr(latest["Revenue from Operations"]))
        st.metric("Net profit", fmt_cr(latest["Net Profit"]))
    st.subheader("What this dashboard covers")
    st.write("Revenue and earnings trends • profitability • balance-sheet structure • cash flow • selected red-flag indicators • scenario-based forecast.")
    st.warning("Before final submission, cross-check at least two years against BEL annual reports and retain page references in the source register.")

elif page == "2. Summary Cockpit":
    st.subheader("Summary Cockpit")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Revenue", fmt_cr(latest["Revenue from Operations"]), fmt_pct(latest["Revenue Growth %"]))
    c2.metric("Net Profit", fmt_cr(latest["Net Profit"]), fmt_pct(latest["PAT Growth %"]))
    c3.metric("PAT Margin", fmt_pct(latest["PAT Margin %"]))
    c4.metric("CFO / PAT", "—" if pd.isna(latest["CFO / PAT"]) else f'{latest["CFO / PAT"]:.2f}x')
    c5, c6, c7, c8 = st.columns(4)
    c5.metric("EBITDA (derived)", fmt_cr(latest["EBITDA (derived)"]))
    c6.metric("ROE", fmt_pct(latest["ROE %"]))
    c7.metric("ROA", fmt_pct(latest["ROA %"]))
    c8.metric("Debt / Equity", "—" if pd.isna(latest["Debt to Equity"]) else f'{latest["Debt to Equity"]:.2f}x')
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Revenue from Operations", "Revenue from Operations — selected-year trend"), use_container_width=True)
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Net Profit", "Net Profit — selected-year trend"), use_container_width=True)
    st.caption("Growth comparison is calculated against the immediately preceding financial year in the source dataset, even if that year is outside the selected display range.")

elif page == "3. 10-Year Performance":
    st.subheader("Financial Performance")
    metric = st.selectbox("Choose financial metric", ["Revenue from Operations", "Net Profit", "Profit Before Tax", "EBITDA (derived)", "Cash Flow from Operating Activities", "Dividend Amount"])
    st.plotly_chart(chart_line(filtered_df.reset_index(), metric, f"{metric} — selected-year trend"), use_container_width=True)
    st.dataframe(filtered_df[["Revenue from Operations", "Revenue Growth %", "Profit Before Tax", "Net Profit", "PAT Growth %", "PAT Margin %"]].style.format("{:,.2f}"), use_container_width=True)
    st.download_button("Download displayed financial data (CSV)", filtered_df.reset_index().to_csv(index=False).encode("utf-8"), "BEL_financial_data_selected_years.csv", "text/csv")

elif page == "4. Profitability & Health":
    st.subheader("Profitability & Financial Health")
    metrics = ["PAT Margin %", "EBITDA Margin %", "ROE %", "ROA %", "Asset Turnover", "Debt to Equity"]
    selected = st.multiselect("Select indicators", metrics, default=["PAT Margin %", "EBITDA Margin %", "ROE %", "ROA %"])
    if selected:
        plot = filtered_df[selected].reset_index().melt(id_vars="Financial Year", var_name="Indicator", value_name="Value")
        fig = px.line(plot, x="Financial Year", y="Value", color="Indicator", markers=True, title="Profitability and health indicators")
        fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, font_color="#EAF0F8")
        st.plotly_chart(fig, use_container_width=True)
    st.dataframe(filtered_df[metrics].style.format("{:,.2f}"), use_container_width=True)
    st.caption("ROE and ROA use average opening/closing balance-sheet values; first-year values are unavailable where opening balances are not in the dataset.")

elif page == "5. Balance Sheet & Cash Flow":
    st.subheader("Balance Sheet & Cash Flow")
    left, right = st.columns(2)
    with left:
        bal = filtered_df[["Equity Share Capital", "Reserves", "Borrowings", "Other Liabilities"]].reset_index().melt(id_vars="Financial Year", var_name="Component", value_name="₹ crore")
        fig = px.bar(bal, x="Financial Year", y="₹ crore", color="Component", title="Liability and funding structure")
        fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, font_color="#EAF0F8")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        cf = filtered_df[["Cash Flow from Operating Activities", "Cash Flow from Investing Activities", "Cash Flow from Financing Activities"]].reset_index().melt(id_vars="Financial Year", var_name="Cash flow", value_name="₹ crore")
        fig = px.bar(cf, x="Financial Year", y="₹ crore", color="Cash flow", barmode="group", title="Cash flow by activity")
        fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, font_color="#EAF0F8")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Working capital indicators")
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Trade Receivables", "Trade receivables"), use_container_width=True)
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Inventory", "Inventory"), use_container_width=True)
    st.dataframe(filtered_df[["Total Assets", "Borrowings", "Trade Receivables", "Inventory", "Cash and Bank", "Cash Flow from Operating Activities", "Net Change in Cash"]], use_container_width=True)

elif page == "6. Red Flag Check":
    st.subheader("Red Flag Check")
    st.warning("These are screening indicators, not proof of misconduct or fraud. Investigate context and disclosures before drawing conclusions.")
    cols = st.columns(3)
    cols[0].metric("CFO / PAT (latest selected year)", "—" if pd.isna(latest["CFO / PAT"]) else f'{latest["CFO / PAT"]:.2f}x')
    cols[1].metric("Accruals ratio", fmt_pct(latest["Accruals Ratio %"]))
    cols[2].metric("Receivables growth", fmt_pct(latest["Receivables Growth %"]))
    st.plotly_chart(chart_line(filtered_df.reset_index(), "CFO / PAT", "Operating cash flow / Net profit", "x"), use_container_width=True)
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Accruals Ratio %", "Accruals ratio", "% of average assets"), use_container_width=True)
    st.plotly_chart(chart_line(filtered_df.reset_index(), "Receivables less Revenue Growth (pp)", "Receivables growth less revenue growth", "percentage points"), use_container_width=True)
    st.dataframe(filtered_df[["Revenue Growth %", "Receivables Growth %", "Receivables less Revenue Growth (pp)", "CFO / PAT", "Accruals Ratio %"]], use_container_width=True)
    st.markdown("**Beneish M-Score:** Not calculated in this version. The supplied export does not provide all required component inputs on a sufficiently clear and consistent basis. Do not substitute estimates.")
    st.caption("A negative CFO/PAT or receivables growing faster than revenue can be a warning sign requiring explanation; it is not, by itself, evidence of fraud.")

elif page == "7. Forecast Studio":
    st.subheader("Forecast Studio — illustrative next financial year scenario")
    st.caption(f"Forecast base year: {filtered_df.index[-1]}. Scenario model is a user-controlled sensitivity exercise, not company guidance.")
    base_growth = st.slider("Revenue growth assumption (%)", -20.0, 40.0, 12.0, 0.5)
    margin = st.slider("PAT margin assumption (%)", 5.0, 35.0, float(np.nan_to_num(latest["PAT Margin %"], nan=20.0)), 0.5)
    bad_growth = st.slider("Bad-case revenue growth (%)", -30.0, 15.0, -5.0, 0.5)
    bad_margin = st.slider("Bad-case PAT margin (%)", 3.0, 25.0, max(3.0, float(np.nan_to_num(latest["PAT Margin %"], nan=20.0))-3), 0.5)
    base_rev = latest["Revenue from Operations"] * (1 + base_growth / 100)
    base_pat = base_rev * margin / 100
    bad_rev = latest["Revenue from Operations"] * (1 + bad_growth / 100)
    bad_pat = bad_rev * bad_margin / 100
    x1, x2 = st.columns(2)
    with x1:
        st.markdown("### Base case")
        st.metric("Illustrative revenue", fmt_cr(base_rev))
        st.metric("Illustrative PAT", fmt_cr(base_pat))
    with x2:
        st.markdown("### Bad case")
        st.metric("Illustrative revenue", fmt_cr(bad_rev))
        st.metric("Illustrative PAT", fmt_cr(bad_pat))
    scenario = pd.DataFrame({"Scenario": ["Base case", "Bad case"], "Revenue (₹ Cr)": [base_rev, bad_rev], "PAT (₹ Cr)": [base_pat, bad_pat]})
    fig = px.bar(scenario, x="Scenario", y=["Revenue (₹ Cr)", "PAT (₹ Cr)"], barmode="group", title="Illustrative scenarios")
    fig.update_layout(template="plotly_dark", paper_bgcolor=PANEL, plot_bgcolor=PANEL, font_color="#EAF0F8")
    st.plotly_chart(fig, use_container_width=True)
    st.info("Assumptions are editable. No external forecast or management guidance is embedded.")

elif page == "8. Source Register":
    st.subheader("Source Register & Methodology")
    st.dataframe(pd.read_excel(DATA_FILE, sheet_name="Source Register"), use_container_width=True)
    st.subheader("Calculation methodology")
    st.dataframe(pd.read_excel(DATA_FILE, sheet_name="Methodology"), use_container_width=True)
    st.markdown("""
    **Data provenance:** User-provided Screener consolidated Excel export. Raw export tabs are preserved in the companion workbook.
    **Annual-report cross-check:** BEL Integrated Annual Report 2025–26, consolidated statements: Balance Sheet p.286, Profit & Loss p.288, Cash Flow p.292 (PDF printed page references to be confirmed against the exact copy used by the team).
    **Caution:** Screener figures are reproduced from the supplied workbook. This dashboard does not independently audit the company's accounts.
    """)
    st.download_button("Download master workbook", DATA_FILE.read_bytes(), "BEL_Master_Data.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

st.markdown("---")
st.caption("BEL FinPulse | Academic project | Source-based financial analysis | Not investment advice")
