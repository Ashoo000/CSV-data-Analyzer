import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

PALETTE = ["#a78bfa", "#38bdf8", "#f472b6", "#34d399", "#fbbf24", "#fb7185", "#818cf8", "#2dd4bf"]

# ---------- Page setup ----------
st.set_page_config(page_title="Smart CSV Analyzer", page_icon="📊", layout="wide")

# ---------- Custom CSS: all colors and styling live here ----------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Poppins', sans-serif; }

/* Animated gradient background (change these 4 colors to change the whole theme) */
.stApp {
    background: linear-gradient(-45deg, #0f0c29, #1e1b4b, #312e81, #0f172a);
    background-size: 400% 400%;
    animation: gradientShift 18s ease infinite;
    color: #e2e8f0;
}
@keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1250px; }

/* Make all normal text light so it is readable on the dark background */
.stApp p, .stApp li, .stApp label, .stApp span,
[data-testid="stWidgetLabel"] p, [data-testid="stMarkdownContainer"] p { color: #e2e8f0; }
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #f1f5f9; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: #94a3b8 !important; }

/* Hero header */
.hero {
    padding: 28px 32px;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(167,139,250,0.25), rgba(56,189,248,0.15));
    border: 1px solid rgba(255,255,255,0.12);
    backdrop-filter: blur(14px);
    margin-bottom: 26px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.35);
}
.hero h1 {
    margin: 0; font-size: 2.3rem; font-weight: 700;
    background: linear-gradient(90deg, #c4b5fd, #7dd3fc, #f9a8d4);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero p { margin: 6px 0 0 0; color: #cbd5e1 !important; font-weight: 300; font-size: 1.02rem; }

/* Glass metric cards */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px;
    padding: 18px 20px;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 28px rgba(0,0,0,0.3);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
[data-testid="stMetric"]:hover { transform: translateY(-5px); box-shadow: 0 14px 36px rgba(124,58,237,0.35); }
[data-testid="stMetricLabel"] p { color: #94a3b8 !important; letter-spacing: 0.4px; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color: #f8fafc !important; font-weight: 700; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(30,27,75,0.96), rgba(15,23,42,0.96));
    border-right: 1px solid rgba(255,255,255,0.08);
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: #c4b5fd; }

/* Tabs */
button[data-baseweb="tab"] {
    background: rgba(255,255,255,0.05);
    border-radius: 12px 12px 0 0;
    margin-right: 6px;
    padding: 10px 18px;
}
button[data-baseweb="tab"] p { color: #cbd5e1 !important; font-weight: 500; }
button[data-baseweb="tab"][aria-selected="true"] { background: rgba(139,92,246,0.35); }
button[data-baseweb="tab"][aria-selected="true"] p { color: #ffffff !important; }

/* Buttons (including download and file-upload browse button) */
[data-testid^="stBaseButton"] {
    background: linear-gradient(135deg, #8b5cf6, #06b6d4) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    font-weight: 600;
    box-shadow: 0 6px 18px rgba(139,92,246,0.35);
    transition: all 0.25s ease;
}
[data-testid^="stBaseButton"] p { color: #ffffff !important; }
[data-testid^="stBaseButton"]:hover { transform: translateY(-2px) scale(1.02); box-shadow: 0 10px 26px rgba(6,182,212,0.45); }

/* Inputs, dropdowns */
[data-baseweb="select"] > div, [data-baseweb="input"] > div {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
}
[data-baseweb="select"] *, [data-baseweb="input"] input { color: #f1f5f9 !important; }

/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,0.06);
    border: 1.5px dashed rgba(167,139,250,0.6);
    border-radius: 16px;
}
[data-testid="stFileUploaderDropzone"] span, [data-testid="stFileUploaderDropzone"] small { color: #e2e8f0 !important; }

/* Alerts */
[data-testid="stAlert"] { border-radius: 16px; border: 1px solid rgba(255,255,255,0.1); }

/* Custom glass table (replaces the default white table so it matches the theme) */
.table-wrap {
    overflow: auto;
    max-height: 420px;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.12);
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    margin-bottom: 14px;
}
.glass-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; color: #e2e8f0; }
.glass-table thead th {
    position: sticky; top: 0;
    background: rgba(76,29,149,0.85);
    color: #f5f3ff; text-align: left;
    padding: 10px 14px; font-weight: 600; white-space: nowrap;
}
.glass-table tbody td, .glass-table tbody th {
    padding: 8px 14px; border-top: 1px solid rgba(255,255,255,0.07);
    color: #e2e8f0; text-align: left; font-weight: 400; white-space: nowrap;
}
.glass-table tbody tr:hover { background: rgba(139,92,246,0.18); }

/* Section titles */
.section-title {
    font-size: 1.15rem; font-weight: 600; margin: 18px 0 10px 0; color: #f1f5f9;
    display: flex; align-items: center; gap: 10px;
}
.section-title::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, rgba(167,139,250,0.6), transparent); }

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-thumb { background: #6d28d9; border-radius: 10px; }
</style>
""",
    unsafe_allow_html=True,
)


# ---------- Helper functions ----------
def section(title):
    """Styled sub-heading."""
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def show_table(data, index=False):
    """Show a DataFrame as a themed glass table."""
    html = data.to_html(classes="glass-table", border=0, na_rep="—", index=index)
    st.markdown(f'<div class="table-wrap">{html.replace(chr(10), "")}</div>', unsafe_allow_html=True)


def show_chart(fig):
    """Make a Plotly chart transparent and match the theme, then display it."""
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Poppins, sans-serif", color="#e2e8f0"),
        title_font=dict(size=17, color="#f1f5f9"),
        margin=dict(l=20, r=20, t=55, b=20),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        colorway=PALETTE,
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.08)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.08)")
    st.plotly_chart(fig, width="stretch")


# ---------- Hero header ----------
st.markdown(
    """
<div class="hero">
    <h1>📊 Smart CSV Data Analyzer</h1>
    <p>Upload any CSV, understand your data, clean it, build charts, and download the result.</p>
</div>
""",
    unsafe_allow_html=True,
)


# ---------- Sample data ----------
@st.cache_data
def load_sample_data():
    rng = np.random.default_rng(42)
    n = 300
    df = pd.DataFrame({
        "Date": pd.date_range("2025-01-01", periods=n, freq="D"),
        "Region": rng.choice(["Lahore", "Karachi", "Islamabad", "Multan"], n),
        "Product": rng.choice(["Laptop", "Phone", "Tablet", "Headphones"], n),
        "Units": rng.integers(1, 20, n),
        "Price": rng.integers(50, 1000, n),
    })
    df["Revenue"] = df["Units"] * df["Price"]
    # A few missing values and duplicates so the cleaning options can be tested
    df.loc[rng.choice(n, 15, replace=False), "Price"] = np.nan
    df = pd.concat([df, df.iloc[:5]], ignore_index=True)
    return df


# ---------- Sidebar: data source ----------
st.sidebar.header("⚙️ Settings")
uploaded = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])

if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
    except UnicodeDecodeError:
        uploaded.seek(0)
        df = pd.read_csv(uploaded, encoding="latin-1")
    except Exception as e:
        st.error(f"Could not read the file: {e}")
        st.stop()
    st.sidebar.success(f"Loaded: {uploaded.name}")
else:
    df = load_sample_data()
    st.sidebar.info("Using sample data. Upload your own CSV to analyze it.")

# ---------- Sidebar: cleaning options ----------
st.sidebar.subheader("🧹 Data Cleaning")
if st.sidebar.checkbox("Remove duplicate rows"):
    df = df.drop_duplicates()

missing_option = st.sidebar.selectbox(
    "What to do with missing values?",
    ["Do nothing", "Delete rows", "Fill numeric with mean"],
)
if missing_option == "Delete rows":
    df = df.dropna()
elif missing_option == "Fill numeric with mean":
    num_cols_tmp = df.select_dtypes(include="number").columns
    df[num_cols_tmp] = df[num_cols_tmp].fillna(df[num_cols_tmp].mean())

num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(exclude="number").columns.tolist()

# ---------- Top metrics ----------
c1, c2, c3, c4 = st.columns(4)
c1.metric("📄 Rows", f"{df.shape[0]:,}")
c2.metric("🧱 Columns", df.shape[1])
c3.metric("❓ Missing values", int(df.isna().sum().sum()))
c4.metric("♊ Duplicate rows", int(df.duplicated().sum()))

st.write("")

# ---------- Tabs ----------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["👀 Preview", "📈 Summary", "❓ Missing Values", "🎨 Charts", "🔗 Correlation"]
)

# Tab 1: Preview
with tab1:
    max_rows = max(6, min(100, len(df)))
    rows = st.slider("How many rows to show?", 5, max_rows, min(10, max_rows))
    show_table(df.head(rows))
    section("Column types")
    show_table(pd.DataFrame({"Column": df.columns, "Type": df.dtypes.astype(str).values}))

# Tab 2: Summary statistics
with tab2:
    if num_cols:
        section("Numeric columns")
        show_table(df[num_cols].describe().T.round(2), index=True)
    else:
        st.warning("This data has no numeric columns.")
    if cat_cols:
        section("Text columns")
        show_table(df[cat_cols].describe().T, index=True)

# Tab 3: Missing values
with tab3:
    missing = df.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    if missing.empty:
        st.success("No missing values! 🎉")
    else:
        miss_df = missing.reset_index()
        miss_df.columns = ["Column", "Missing Count"]
        miss_df["Missing %"] = (miss_df["Missing Count"] / len(df) * 100).round(2)
        show_table(miss_df)
        show_chart(px.bar(miss_df, x="Column", y="Missing Count", title="Missing values per column",
                          color_discrete_sequence=PALETTE))

# Tab 4: Charts
with tab4:
    chart_type = st.selectbox("Chart type", ["Histogram", "Bar", "Line", "Scatter", "Box", "Pie"])
    all_cols = df.columns.tolist()

    try:
        if chart_type == "Histogram":
            if not num_cols:
                st.warning("A histogram needs a numeric column.")
            else:
                x = st.selectbox("Column", num_cols)
                bins = st.slider("Bins", 5, 100, 30)
                show_chart(px.histogram(df, x=x, nbins=bins, color_discrete_sequence=PALETTE))

        elif chart_type == "Bar":
            x = st.selectbox("X axis (category)", all_cols)
            y = st.selectbox("Y axis (number)", num_cols) if num_cols else None
            agg = st.selectbox("Aggregation", ["sum", "mean", "count"])
            if y:
                grouped = df.groupby(x)[y].agg(agg).reset_index()
                show_chart(px.bar(grouped, x=x, y=y, color=x, color_discrete_sequence=PALETTE))

        elif chart_type == "Line":
            x = st.selectbox("X axis", all_cols)
            y = st.selectbox("Y axis", num_cols) if num_cols else None
            if y:
                fig = px.line(df.sort_values(x), x=x, y=y)
                fig.update_traces(line=dict(color="#38bdf8", width=3))
                show_chart(fig)

        elif chart_type == "Scatter":
            if len(num_cols) < 2:
                st.warning("A scatter plot needs at least 2 numeric columns.")
            else:
                x = st.selectbox("X axis", num_cols, index=0)
                y = st.selectbox("Y axis", num_cols, index=1)
                color = st.selectbox("Color by (optional)", [None] + cat_cols)
                show_chart(px.scatter(df, x=x, y=y, color=color, color_discrete_sequence=PALETTE))

        elif chart_type == "Box":
            y = st.selectbox("Numeric column", num_cols) if num_cols else None
            x = st.selectbox("Group by (optional)", [None] + cat_cols)
            if y:
                show_chart(px.box(df, x=x, y=y, color=x, color_discrete_sequence=PALETTE))

        elif chart_type == "Pie":
            names = st.selectbox("Category column", cat_cols) if cat_cols else None
            values = st.selectbox("Value column", num_cols) if num_cols else None
            if names and values:
                grouped = df.groupby(names)[values].sum().reset_index()
                fig = px.pie(grouped, names=names, values=values, hole=0.5, color_discrete_sequence=PALETTE)
                fig.update_traces(marker=dict(line=dict(color="#0f172a", width=2)))
                show_chart(fig)
    except Exception as e:
        st.error(f"Could not build the chart: {e}")

# Tab 5: Correlation
with tab5:
    if len(num_cols) >= 2:
        corr = df[num_cols].corr()
        show_chart(px.imshow(corr, text_auto=".2f", color_continuous_scale="Viridis", zmin=-1, zmax=1))
        st.caption("1 = strong positive relation, -1 = strong negative relation, 0 = no relation.")
    else:
        st.warning("Correlation needs at least 2 numeric columns.")

# ---------- Download cleaned data ----------
st.divider()
st.download_button(
    "⬇️ Download cleaned data (CSV)",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="cleaned_data.csv",
    mime="text/csv",
)