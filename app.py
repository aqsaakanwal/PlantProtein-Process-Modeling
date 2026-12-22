
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="PlantProtein | Process Modeling",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

# =====================================================
# COMPLETE DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

/* COLORS */

:root {
    --navy: #071827;
    --card: #142D40;
    --green: #55D6A5;
    --white: #FFFFFF;
    --text: #DCE7ED;
    --muted: #B9CBD5;
    --border: #38576B;
}

/* REMOVE TOP WHITE HEADER */

[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
    display: none !important;
}

[data-testid="stToolbar"] {
    display: none !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #071827 !important;
}

[data-testid="stAppViewContainer"] .main .block-container {
    padding-top: 1.2rem !important;
    max-width: 1450px;
}

/* MAIN BACKGROUND IMAGE */

.stApp {
    background-color: #071827 !important;

    background-image:
        linear-gradient(
            rgba(5, 17, 29, 0.72),
            rgba(5, 17, 29, 0.82)
        ),
        url("https://images.unsplash.com/photo-1532187863486-abf9dbad1b69?w=1920&auto=format&fit=crop") !important;

    background-size: cover !important;
    background-position: center center !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;

    color: #FFFFFF !important;
    font-family: 'DM Sans', sans-serif;
}

/* MAIN TEXT */

h1, h2, h3, h4 {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif !important;
}

p, li {
    color: #DCE7ED !important;
    line-height: 1.7;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #091D2D 0%,
        #102C3C 55%,
        #0A1C2B 100%
    ) !important;

    border-right: 1px solid #3C6B70 !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 25px 16px;
}

[data-testid="stSidebar"] * {
    color: #F4F8FA !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* SIDEBAR BRAND */

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    color: #FFFFFF !important;
    letter-spacing: -1px;
}

.brand span {
    color: #55D6A5 !important;
}

.eyebrow {
    color: #55D6A5 !important;
    font-size: 11px;
    letter-spacing: 2.5px;
    font-weight: 800;
}

/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #AFC4D0 !important;
    font-size: 11px !important;
    font-weight: 800 !important;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

/* HIDE RADIO CIRCLES */

[data-testid="stSidebar"] [data-testid="stRadio"] [data-baseweb="radio"] {
    display: none !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] input[type="radio"] {
    display: none !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 8px;
}

/* NAVIGATION ITEMS */

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    display: flex !important;
    align-items: center !important;
    background: rgba(255,255,255,0.035) !important;
    border: 1px solid transparent !important;
    border-radius: 9px !important;
    padding: 11px 14px !important;
    margin-bottom: 7px !important;
    cursor: pointer !important;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(85,214,165,0.10) !important;
    border-color: #397A6A !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #DCE7ED !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    margin: 0 !important;
}

/* ACTIVE NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: rgba(85,214,165,0.16) !important;
    border: 1px solid #55D6A5 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
    color: #75E0B9 !important;
    font-weight: 800 !important;
}

/* SIDEBAR DIVIDERS */

[data-testid="stSidebar"] hr {
    border-color: #345365 !important;
    margin-top: 22px;
    margin-bottom: 22px;
}

/* HERO SECTION */

.hero {
    padding: 48px 40px;
    border: 1px solid #3D8874;
    border-radius: 22px;

    background: linear-gradient(
        110deg,
        rgba(10, 42, 53, 0.97),
        rgba(12, 35, 51, 0.94)
    );

    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(0,0,0,.18);
}

.hero h1 {
    font-size: clamp(34px, 4vw, 52px) !important;
    line-height: 1.2;
}

.hero p {
    color: #E1EBF0 !important;
    max-width: 760px;
}

/* METRIC CARDS */

.metric-card {
    background: rgba(20, 45, 64, 0.98);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 21px;
    min-height: 125px;
}

.metric-label {
    color: var(--text) !important;
    font-size: 12px;
}

.metric-value {
    color: var(--green) !important;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-caption {
    color: var(--muted) !important;
    font-size: 11px;
}

/* CONTENT CARDS */

.panel {
    background: rgba(20, 45, 64, 0.98);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 21px;
    margin-bottom: 14px;
    box-shadow: 0 5px 18px rgba(0,0,0,.12);
}

.panel h3 {
    font-size: 17px !important;
}

.panel p {
    font-size: 13px;
    color: var(--text) !important;
}

/* SECTION HEADINGS */

.section-heading {
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    font-weight: 800;
    color: #FFFFFF;
    margin-top: 28px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 20px;
}

/* INPUTS */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #183344 !important;
    color: #FFFFFF !important;
    border: 1px solid #547184 !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] > div {
    background: #183344 !important;
    border: 1px solid #547184 !important;
    border-radius: 8px !important;
    color: #FFFFFF !important;
}

div[data-baseweb="select"] span {
    color: #FFFFFF !important;
}

/* SLIDERS */

.stSlider [data-baseweb="slider"] div[role="slider"] {
    background-color: #55D6A5 !important;
    border-color: #55D6A5 !important;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    background: #55D6A5 !important;
    color: #071827 !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    padding: 10px 20px !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #91EBCB !important;
    color: #071827 !important;
}

/* DATA TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
}

[data-testid="stMetricValue"] {
    color: var(--green) !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* FOOTER */

hr {
    border-color: var(--border) !important;
}

.footer {
    border-top: 1px solid var(--border);
    margin-top: 45px;
    padding-top: 20px;
    color: var(--muted) !important;
    font-size: 11px;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "scenarios" not in st.session_state:
    st.session_state.scenarios = []

if "uploaded_df" not in st.session_state:
    st.session_state.uploaded_df = None


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def metric(label, value, caption=""):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def section(title, subtitle=None):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def panel(number, title, description, detail=None):
    detail_html = f"<p>{detail}</p>" if detail else ""

    st.markdown(f"""
    <div class="panel">
        <div class="eyebrow">{number}</div>
        <h3>{title}</h3>
        <p>{description}</p>
        {detail_html}
    </div>
    """, unsafe_allow_html=True)


def chart_layout(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#071827",
        plot_bgcolor="#142D40",
        font=dict(color="#FFFFFF"),
        height=height,
        margin=dict(l=25, r=25, t=55, b=35),
        xaxis=dict(gridcolor="#38576B"),
        yaxis=dict(gridcolor="#38576B")
    )
    return fig


def footer():
    st.markdown("""
    <div class="footer">
        PLANTPROTEIN PROCESS MODELING · RESEARCH PROTOTYPE · 2026
        <br>
        Computational research environment · Scientific evidence required
    </div>
    """, unsafe_allow_html=True)


def locate_csv(filename):
    locations = [
        BASE_DIR / "tables" / filename,
        BASE_DIR / "tables" / "data" / filename,
        BASE_DIR / "data" / filename,
        BASE_DIR / filename,
        BASE_DIR / "integrated_outputs" / filename
    ]

    for path in locations:
        if path.is_file():
            return path

    for folder in BASE_DIR.iterdir():
        if folder.is_dir() and folder.name not in {
            ".venv", "venv", "__pycache__"
        }:
            matches = list(folder.rglob(filename))
            if matches:
                return matches[0]

    return None


def load_csv(filename):
    path = locate_csv(filename)

    if path is None:
        return None, None

    try:
        data = pd.read_csv(
            path,
            encoding="utf-8-sig",
            low_memory=False
        )
        data.columns = data.columns.astype(str).str.strip()
        return data, path

    except Exception as error:
        st.error(f"Unable to read {filename}: {error}")
        return None, path


def quality_label(kind):
    kind = str(kind).strip().lower()

    if kind in {"earlier_method", "protocol_deviation"}:
        return "Not directly comparable"

    if kind in {"method_development", "weak_signal", "other"}:
        return "Caution"

    return "Documented caveat"


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">🧬 Plant<span>Protein</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="eyebrow">RESEARCH & PROCESS ENGINEERING</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### RESEARCH WORKSPACE")

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Experiment Studio",
            "Data Explorer",
            "Regression Modeling",
            "Data Quality",
            "Functional Properties",
            "Research Insights"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### RESEARCH PROFILE")

    st.markdown("""
    **Plant Protein Processing**

    Structure–Function Relationships

    Computational Analysis
    """)

    st.divider()

    st.markdown(
        '<div class="eyebrow">PROJECT STATUS</div>',
        unsafe_allow_html=True
    )

    st.caption("● Research prototype environment")
    st.caption("Dataset: Data Garden 2026.1")


# =====================================================
# OVERVIEW
# =====================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">FOOD SCIENCE · PROCESS ENGINEERING</div>
        <h1>Understanding the Science<br>Behind Plant Proteins.</h1>
        <p>
        Explore the relationship between processing conditions,
        protein functionality and product quality through
        computational analysis and scientific visualization.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section("Research Overview")

    cols = st.columns(4)

    with cols[0]:
        metric("Functional properties", "04")

    with cols[1]:
        metric("Processing variables", "05")

    with cols[2]:
        metric("Data management", "CSV")

    with cols[3]:
        metric("Analysis modules", "04")

    section("Processing & Functionality")

    temperatures = [30, 40, 50, 60, 70, 80, 90]

    illustrative_data = {
        "Solubility": [42, 48, 57, 65, 72, 70, 63],
        "Emulsification": [35, 42, 49, 55, 62, 66, 60],
        "Foaming": [28, 35, 43, 53, 59, 64, 58]
    }

    fig = go.Figure()

    for name, values in illustrative_data.items():
        fig.add_trace(go.Scatter(
            x=temperatures,
            y=values,
            mode="lines+markers",
            name=name
        ))

    fig.update_layout(
        title="Illustrative Functional Profiles",
        xaxis_title="Temperature (°C)",
        yaxis_title="Illustrative relative index"
    )

    st.plotly_chart(
        chart_layout(fig),
        use_container_width=True
    )

    section("Research Dimensions")

    cols = st.columns(4)

    items = [
        ("01", "Solubility", "Protein dissolution behaviour"),
        ("02", "Emulsification", "Interfacial functionality"),
        ("03", "Foaming", "Foam formation and stability"),
        ("04", "Gelation", "Network formation properties")
    ]

    for col, item in zip(cols, items):
        with col:
            panel(*item)

    st.info(
        "Overview chart values are illustrative demonstration data, "
        "not experimental findings."
    )


# =====================================================
# EXPERIMENT STUDIO
# =====================================================

elif page == "Experiment Studio":

    st.markdown(
        '<div class="eyebrow">RESEARCH WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.title("Experiment Studio")

    left, right = st.columns([1.2, 0.8])

    with left:

        section("Processing Configuration")

        protein = st.selectbox(
            "Plant protein source",
            [
                "Soy protein",
                "Pea protein",
                "Wheat protein",
                "Rice protein",
                "Chickpea protein",
                "Lentil protein"
            ]
        )

        method = st.selectbox(
            "Processing method",
            [
                "Thermal treatment",
                "pH adjustment",
                "High-pressure processing",
                "Ultrasound",
                "Enzymatic treatment"
            ]
        )

        temperature = st.slider(
            "Temperature (°C)", 20, 100, 70
        )

        ph = st.slider(
            "pH", 2.0, 10.0, 7.0, step=0.1
        )

        processing_time = st.slider(
            "Processing time (minutes)", 1, 120, 30
        )

        concentration = st.slider(
            "Protein concentration (%)", 1, 30, 10
        )

        scenario_name = st.text_input(
            "Research scenario name",
            placeholder="Enter scenario name"
        )

        if st.button("Save Research Scenario", use_container_width=True):

            st.session_state.scenarios.append({
                "Scenario": scenario_name.strip() or
                    f"Scenario {len(st.session_state.scenarios) + 1}",
                "Protein": protein,
                "Method": method,
                "Temperature": temperature,
                "pH": ph,
                "Time": processing_time,
                "Concentration": concentration,
                "Saved at": datetime.now().strftime("%Y-%m-%d %H:%M")
            })

            st.success("Scenario saved successfully.")

    with right:

        section("Configuration Summary")

        panel(
            "CURRENT CONFIGURATION",
            protein,
            f"Method: {method} | Temperature: {temperature} °C | "
            f"pH: {ph} | Time: {processing_time} min | "
            f"Concentration: {concentration}%"
        )

        st.warning(
            "This module records parameters only. "
            "No validated property prediction is performed."
        )

    section("Saved Research Scenarios")

    if st.session_state.scenarios:

        saved = pd.DataFrame(st.session_state.scenarios)

        st.dataframe(
            saved,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Scenarios CSV",
            saved.to_csv(index=False).encode("utf-8"),
            "plantprotein_scenarios.csv",
            "text/csv"
        )

        if st.button("Clear All Scenarios"):
            st.session_state.scenarios = []
            st.rerun()

    else:
        st.caption("No saved scenarios yet.")


# =====================================================
# DATA EXPLORER
# =====================================================

elif page == "Data Explorer":

    st.markdown(
        '<div class="eyebrow">DATA MANAGEMENT & ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.title("Data Explorer")

    st.write(
        "Explore datasets through statistical analysis, "
        "protein-source comparison and scientific visualization."
    )

    uploaded_file = st.file_uploader(
        "Upload experimental dataset (CSV)",
        type=["csv"],
        key="main_csv"
    )

    df = None
    source = None

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            if df.empty:
                st.error("The uploaded file is empty.")
                df = None
            else:
                st.session_state.uploaded_df = df
                source = "User-uploaded CSV"
                st.success("Dataset loaded successfully.")

        except Exception as error:
            st.error(f"Unable to read CSV: {error}")

    elif st.session_state.uploaded_df is not None:

        df = st.session_state.uploaded_df
        source = "Previously loaded CSV"

    else:

        df, integrated_path = load_csv("integrated_dataset.csv")

        if df is not None and not df.empty:
            st.session_state.uploaded_df = df
            source = f"Project integrated dataset: {integrated_path}"

    if df is not None:

        st.caption(f"Active data source: {source}")

        numeric = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        categorical = df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        section("Dataset Summary")

        cols = st.columns(4)

        with cols[0]:
            metric("Observations", str(len(df)))

        with cols[1]:
            metric("Variables", str(df.shape[1]))

        with cols[2]:
            metric("Missing values", str(df.isna().sum().sum()))

        with cols[3]:
            metric("Numeric variables", str(len(numeric)))

        section("Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        section("Descriptive Statistics")

        if numeric:

            stats = df[numeric].describe().T

            st.dataframe(
                stats.round(3),
                use_container_width=True
            )

            st.download_button(
                "Download Statistical Summary",
                stats.to_csv().encode("utf-8"),
                "plant_protein_statistics.csv",
                "text/csv"
            )

        if len(numeric) >= 2:

            section("Correlation Analysis")

            corr = df[numeric].corr()

            heatmap = px.imshow(
                corr,
                text_auto=".2f",
                color_continuous_scale="Teal",
                zmin=-1,
                zmax=1,
                title="Pearson Correlation Matrix"
            )

            st.plotly_chart(
                chart_layout(heatmap, 460),
                use_container_width=True
            )

            st.download_button(
                "Download Correlation Matrix",
                corr.to_csv().encode("utf-8"),
                "correlation_matrix.csv",
                "text/csv"
            )

        if categorical and numeric:

            section("Protein Source Comparison")

            group_col = st.selectbox(
                "Grouping variable",
                categorical,
                key="group_col"
            )

            measure = st.selectbox(
                "Measurement",
                numeric,
                key="group_measure"
            )

            grouped = (
                df[[group_col, measure]]
                .dropna()
                .groupby(group_col)[measure]
                .agg(["count", "mean", "std", "min", "max"])
                .reset_index()
            )

            st.dataframe(
                grouped.round(3),
                use_container_width=True,
                hide_index=True
            )

            bar = px.bar(
                grouped,
                x=group_col,
                y="mean",
                color=group_col,
                title=f"Mean {measure} by {group_col}"
            )

            st.plotly_chart(
                chart_layout(bar),
                use_container_width=True
            )

            box = px.box(
                df.dropna(subset=[group_col, measure]),
                x=group_col,
                y=measure,
                color=group_col,
                points="all",
                title=f"{measure} Distribution"
            )

            st.plotly_chart(
                chart_layout(box),
                use_container_width=True
            )

        if len(numeric) >= 2:

            section("Variable Relationship Explorer")

            x = st.selectbox(
                "X-axis variable",
                numeric,
                key="data_x"
            )

            y = st.selectbox(
                "Y-axis variable",
                numeric,
                index=min(1, len(numeric) - 1),
                key="data_y"
            )

            scatter = px.scatter(
                df,
                x=x,
                y=y,
                title=f"{y} vs {x}"
            )

            st.plotly_chart(
                chart_layout(scatter),
                use_container_width=True
            )

        st.info(
            "Statistics describe the loaded dataset. "
            "Correlation does not establish causation."
        )

    else:

        st.info(
            "No integrated dataset was found. Upload a CSV or place "
            "integrated_dataset.csv inside integrated_outputs."
        )


# =====================================================
# REGRESSION MODELING
# =====================================================

elif page == "Regression Modeling":

    st.markdown(
        '<div class="eyebrow">COMPUTATIONAL MODELING</div>',
        unsafe_allow_html=True
    )

    st.title("Regression Modeling")

    st.write(
        "Explore statistical relationships between processing "
        "conditions and measured functional properties."
    )

    df = st.session_state.uploaded_df

    if df is None:

        st.warning("Load a dataset first in Data Explorer.")

    else:

        numeric = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if len(numeric) < 2:

            st.error("At least two numerical variables are required.")

        else:

            section("Exploratory Analysis Configuration")

            st.warning(
                "The Data Garden dataset contains 36 samples and technical "
                "replicates. A random train/test split may overstate "
                "generalization. This module is exploratory, not a validated "
                "predictive model."
            )

            target = st.selectbox(
                "Target variable",
                numeric,
                index=len(numeric) - 1
            )

            predictors = st.multiselect(
                "Input variables",
                [col for col in numeric if col != target]
            )

            if st.button("Run Exploratory Regression"):

                if not predictors:

                    st.warning("Select at least one input variable.")

                else:

                    model_df = df[
                        predictors + [target]
                    ].dropna()

                    if len(model_df) < 5:

                        st.error(
                            "At least five complete observations are required."
                        )

                    else:

                        from sklearn.linear_model import LinearRegression
                        from sklearn.preprocessing import StandardScaler
                        from sklearn.pipeline import make_pipeline
                        from sklearn.metrics import (
                            mean_absolute_error,
                            mean_squared_error,
                            r2_score
                        )
                        from sklearn.model_selection import train_test_split

                        X = model_df[predictors]
                        y = model_df[target]

                        X_train, X_test, y_train, y_test = train_test_split(
                            X,
                            y,
                            test_size=0.30,
                            random_state=42
                        )

                        model = make_pipeline(
                            StandardScaler(),
                            LinearRegression()
                        )

                        model.fit(X_train, y_train)

                        predictions = model.predict(X_test)

                        r2 = r2_score(y_test, predictions)
                        mae = mean_absolute_error(y_test, predictions)
                        rmse = np.sqrt(
                            mean_squared_error(y_test, predictions)
                        )

                        cols = st.columns(3)

                        with cols[0]:
                            metric("Exploratory R²", f"{r2:.3f}")

                        with cols[1]:
                            metric("MAE", f"{mae:.3f}")

                        with cols[2]:
                            metric("RMSE", f"{rmse:.3f}")

                        plot_df = pd.DataFrame({
                            "Actual": y_test.to_numpy(),
                            "Predicted": predictions
                        })

                        fig = px.scatter(
                            plot_df,
                            x="Actual",
                            y="Predicted",
                            title="Exploratory Actual vs Predicted"
                        )

                        st.plotly_chart(
                            chart_layout(fig),
                            use_container_width=True
                        )

                        coefficients = pd.DataFrame({
                            "Variable": predictors,
                            "Standardized coefficient":
                                model.named_steps[
                                    "linearregression"
                                ].coef_
                        })

                        section("Regression Coefficients")

                        st.dataframe(
                            coefficients,
                            use_container_width=True,
                            hide_index=True
                        )

                        st.download_button(
                            "Download Coefficients",
                            coefficients.to_csv(
                                index=False
                            ).encode("utf-8"),
                            "regression_coefficients.csv",
                            "text/csv"
                        )

                        st.warning(
                            "These metrics are exploratory only. Technical "
                            "replicates are not independent biological "
                            "observations. Do not interpret this result as "
                            "validated predictive performance."
                        )


# =====================================================
# DATA QUALITY
# =====================================================

elif page == "Data Quality":

    st.markdown(
        '<div class="eyebrow">DATA PROVENANCE & RELIABILITY</div>',
        unsafe_allow_html=True
    )

    st.title("Data Quality & Experimental Caveats")

    st.write(
        "Review documented method changes, protocol deviations, weak signals "
        "and measurements that were not collected."
    )

    caveats, caveat_path = load_csv("caveats.csv")
    annotations, annotation_path = load_csv("annotations.csv")

    section("Documented Experimental Caveats")

    if caveats is None:

        st.warning(
            "caveats.csv not found. Place it in the project's tables folder."
        )

    else:

        st.caption(f"Source: {caveat_path}")

        caveat_view = caveats.copy()

        if "caveat_kind" in caveat_view.columns:

            caveat_view.insert(
                0,
                "quality_flag",
                caveat_view["caveat_kind"].map(quality_label)
            )

        cols = st.columns(3)

        with cols[0]:
            metric("Caveat records", str(len(caveat_view)))

        with cols[1]:
            metric(
                "Affected samples",
                str(caveat_view["sample"].nunique())
                if "sample" in caveat_view else "—"
            )

        with cols[2]:
            metric(
                "Assays affected",
                str(caveat_view["assay"].nunique())
                if "assay" in caveat_view else "—"
            )

        if "assay" in caveat_view.columns:

            options = ["All"] + sorted(
                caveat_view["assay"].dropna().astype(str).unique()
            )

            selected = st.selectbox(
                "Filter caveats by assay",
                options,
                key="dq_caveat_assay"
            )

            if selected != "All":
                caveat_view = caveat_view[
                    caveat_view["assay"].astype(str) == selected
                ]

        st.dataframe(
            caveat_view,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Caveat Review",
            caveat_view.to_csv(index=False).encode("utf-8"),
            "plant_protein_caveat_review.csv",
            "text/csv"
        )

    st.divider()

    section("Missing Measurements & No-Result Records")

    if annotations is None:

        st.warning(
            "annotations.csv not found. Place it in the project's tables folder."
        )

    else:

        st.caption(f"Source: {annotation_path}")

        annotation_view = annotations.copy()

        if "status" in annotation_view.columns:

            status_map = {
                "not measured": "Not measured",
                "no result": "No result — test performed, no measurable result"
            }

            annotation_view.insert(
                0,
                "interpretation",
                annotation_view["status"]
                .astype(str)
                .str.lower()
                .map(status_map)
                .fillna("Documented status")
            )

        cols = st.columns(3)

        with cols[0]:
            metric("Annotation records", str(len(annotation_view)))

        with cols[1]:
            metric(
                "Not measured",
                str(
                    (
                        annotation_view["status"]
                        .astype(str)
                        .str.lower() == "not measured"
                    ).sum()
                ) if "status" in annotation_view else "—"
            )

        with cols[2]:
            metric(
                "No result",
                str(
                    (
                        annotation_view["status"]
                        .astype(str)
                        .str.lower() == "no result"
                    ).sum()
                ) if "status" in annotation_view else "—"
            )

        st.dataframe(
            annotation_view,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Annotation Review",
            annotation_view.to_csv(index=False).encode("utf-8"),
            "plant_protein_annotation_review.csv",
            "text/csv"
        )

    st.info(
        "Not measured means no measurement was collected. "
        "No result means the test was attempted but did not produce "
        "a measurable result. Neither should be converted to zero "
        "or silently imputed."
    )


# =====================================================
# FUNCTIONAL PROPERTIES
# =====================================================

elif page == "Functional Properties":

    st.markdown(
        '<div class="eyebrow">PROTEIN CHARACTERIZATION</div>',
        unsafe_allow_html=True
    )

    st.title("Functional Properties")

    properties = [
        (
            "01",
            "Protein Solubility",
            "The ability of proteins to disperse or dissolve in an aqueous environment.",
            "pH, temperature, ionic strength and protein structure."
        ),
        (
            "02",
            "Emulsification",
            "The ability of proteins to facilitate or stabilize oil-water emulsions.",
            "Interfacial adsorption, molecular flexibility and surface properties."
        ),
        (
            "03",
            "Foaming Capacity",
            "The ability of proteins to facilitate foam formation through air incorporation.",
            "Protein concentration, surface activity and processing conditions."
        ),
        (
            "04",
            "Gelation",
            "The formation of a three-dimensional protein network capable of retaining water.",
            "Protein concentration, heating, pH and molecular interactions."
        )
    ]

    for item in properties:
        panel(*item)

    st.info(
        "Actual functional performance depends on the protein system "
        "and experimental conditions."
    )


# =====================================================
# RESEARCH INSIGHTS
# =====================================================

elif page == "Research Insights":

    st.markdown(
        '<div class="eyebrow">SCIENTIFIC INTERPRETATION</div>',
        unsafe_allow_html=True
    )

    st.title("Research Insights")

    st.write(
        "A conceptual framework connecting processing conditions, "
        "protein structure and functional performance."
    )

    section("Processing–Structure–Function Framework")

    stages = [
        (
            "01",
            "Processing Conditions",
            "Temperature, pH, processing time, concentration and processing method."
        ),
        (
            "02",
            "Protein Structure",
            "Protein conformation, aggregation, denaturation and molecular interactions."
        ),
        (
            "03",
            "Functional Properties",
            "Solubility, emulsification, foaming and gelation."
        ),
        (
            "04",
            "Food Product Performance",
            "Potential implications for texture, stability, formulation and product quality."
        )
    ]

    for i, item in enumerate(stages):

        panel(*item)

        if i < 3:
            st.markdown(
                "<div style='text-align:center;color:#55D6A5;"
                "font-size:25px;'>↓</div>",
                unsafe_allow_html=True
            )

    section("Research Development Opportunities")

    c1, c2 = st.columns(2)

    with c1:

        panel(
            "01",
            "Experimental Dataset Development",
            "Build structured datasets containing measured processing conditions "
            "and functional properties."
        )

        panel(
            "02",
            "Comparative Protein Analysis",
            "Investigate differences among plant protein systems."
        )

    with c2:

        panel(
            "03",
            "Computational Modeling",
            "Explore statistical relationships between process variables "
            "and functional outcomes."
        )

        panel(
            "04",
            "Model Validation",
            "Evaluate performance using independent observations "
            "and appropriate statistical methods."
        )

    st.warning(
        "No validated predictive model is currently implemented. "
        "Model development requires verified experimental evidence."
    )


# =====================================================
# FOOTER
# =====================================================

footer()
