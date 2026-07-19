import streamlit as st

from utils.loader import load_file
from utils.validator import data_quality, quality_score
from utils.ai_summary import generate_ai_insights
from utils.pdf_generator import generate_pdf
from utils.plotly_charts import interactive_chart
from utils.analytics import (
    correlation_heatmap,
    missing_values_chart,
    distribution_chart,
    box_plot,
)
from utils.cleaner import *
from utils.gemini_summary import generate_summary



# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="ReportFlow AI",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:3rem;
    padding-right:3rem;
}

h1{
    color:#2563eb;
    font-weight:800;
}

h2,h3{
    color:#1e293b;
}

[data-testid="stMetric"]{
    background: white;
    border-radius:18px;
    padding:18px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    border:1px solid #e5e7eb;
}

.stButton>button{
    width:100%;
    border-radius:12px;
    height:50px;
    background:#2563eb;
    color:white;
    font-size:17px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1d4ed8;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
# 📊 ReportFlow AI
""")

### Transform Raw Data into Actionable Insights

# Upload any CSV or Excel file and instantly receive:

# ✅ Data Quality Analysis

# 📈 Interactive Visualizations

# 🤖 AI-Powered Insights

# 📄 Professional PDF Reports

# ---
   
    st.markdown("---")
    st.markdown("### Features")

    st.success("CSV / Excel Upload")
    st.success("Data Quality Check")
    st.success("Statistics")
    st.success("Interactive Charts")
    st.success("AI Insights")
    st.info("PDF Report")

    

    
# --------------------------------------------------
# Main Header
# --------------------------------------------------

st.info(
    "👋 Welcome! Upload a CSV or Excel file to analyze data, generate AI insights, create interactive charts, and export a professional PDF report."
)

st.markdown("""
<div style="background: linear-gradient(90deg,#2563eb,#7c3aed);
padding:35px;
border-radius:20px;
color:white;
text-align:center;
margin-bottom:25px;">

<h1 style="color:white;font-size:42px;">
📊 ReportFlow AI
</h1>

<h3 style="color:white;">
Transform Raw Data into Actionable Insights
</h3>

<p style="font-size:18px;">
Upload any CSV or Excel file and instantly generate
AI-powered insights, interactive visualizations,
and professional PDF reports.
</p>

</div>
""", unsafe_allow_html=True)

st.divider()

# --------------------------------------------------
# Upload Dataset
# --------------------------------------------------

with st.container(border=True):
    st.subheader("📂 Upload Dataset")
    uploaded_file = st.file_uploader(
        "Choose CSV or Excel",
        type=["csv", "xlsx", "xls"]
    )


# Stop here until user uploads a file
if uploaded_file is None:
    st.info("👆 Upload a dataset to begin.")
    st.stop()

# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

try:

    df = load_file(uploaded_file)
    # --------------------------------------------------
    # Data Processing
    # --------------------------------------------------

    quality = data_quality(df)
    score = quality_score(df)
    insights = generate_ai_insights(df, score)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Dashboard",
    "📈 Analytics",
    "🧹 Clean data",
    "🤖 AI Insights",
    "📄 Report"
])

    st.success("Dataset uploaded successfully! 🎉")

    # --------------------------------------------------
    # Data Quality Dashboard
    # --------------------------------------------------
    with tab1:
        st.subheader("📋 Data Quality Dashboard")
    
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("📄 Rows", quality["rows"])
        col2.metric("📑 Columns", quality["columns"])
        col3.metric("⭐ Quality", f"{score}%")
        col4.metric("⚠ Missing", quality["missing"])

        col5, col6 = st.columns(2)

        col5.metric("🔁 Duplicates", quality["duplicates"])
        col6.metric("🔢 Numeric Columns", quality["numeric"])

        if score >= 90:
            st.success("🟢 Excellent Dataset Quality")
        elif score >= 70:
            st.info("🔵 Good Dataset Quality")
        elif score >= 50:
            st.warning("🟡 Average Dataset Quality")
        else:
            st.error("🔴 Poor Dataset Quality")
        # --------------------------------------------------
        # Quality Score
        # --------------------------------------------------

        st.divider()


        st.markdown(f"### Dataset Quality: **{score}%**")

        st.progress(score / 100)

        

        # --------------------------------------------------
        # Dataset Preview
        # --------------------------------------------------

        st.divider()

        with st.expander("👀 Dataset Preview", expanded=True):
            st.dataframe(df, use_container_width=True)
        # --------------------------------------------------
        # Statistical Summary
        # --------------------------------------------------

        st.divider()
    with tab2:

        st.subheader("📈 Statistical Summary")
        numeric_cols = df.select_dtypes(include="number").columns

        if len(numeric_cols) > 0:
            selected_col = st.selectbox(
                "📊 Select a numeric column",
                numeric_cols
            )
        else:
            st.warning("No numeric columns found.")
            st.stop()

        st.dataframe(df.describe(), use_container_width=True)

        st.divider()

        st.subheader("📊 Interactive Charts")

        interactive_chart(df)
        # heatmap
        st.divider()

        st.subheader("🔥 Correlation Heatmap")

        heatmap = correlation_heatmap(df)

        if heatmap:
            st.plotly_chart(heatmap, use_container_width=True)
        else:
            st.info("Not enough numeric columns.")

        #missing values
        st.divider()

        st.subheader("📉 Missing Values")

        missing_chart = missing_values_chart(df)

        if missing_chart:
            st.plotly_chart(missing_chart, use_container_width=True)
        else:
            st.success("No missing values found!")

        #Distribution chart
        st.divider()

        st.subheader("📊 Distribution")

        histogram = distribution_chart(df, selected_col)

        if histogram:
            st.plotly_chart(histogram, use_container_width=True)

        st.divider()

        st.subheader("📦 Outlier Detection")

        box = box_plot(df, selected_col)

        if box:
            st.plotly_chart(box, use_container_width=True)
        else:
            st.info("No numeric columns available.")

        
    with tab3:
        st.subheader("🧹 Data Cleaning Lab")

        clean_option = st.selectbox(
            "Choose a cleaning operation",
            [
                "Remove Duplicate Rows",
                "Fill Missing Values (Mean)",
                "Fill Missing Values (Median)",
                "Drop Missing Rows"
            ]
        )

        cleaned_df = df.copy()

        if st.button("✨ Apply Cleaning"):

            if clean_option == "Remove Duplicate Rows":
                cleaned_df = remove_duplicates(df)

            elif clean_option == "Fill Missing Values (Mean)":
                cleaned_df = fill_missing_mean(df)

            elif clean_option == "Fill Missing Values (Median)":
                cleaned_df = fill_missing_median(df)

            elif clean_option == "Drop Missing Rows":
                cleaned_df = drop_missing(df)

            # st.success("Dataset cleaned successfully!")
            original_rows = len(df)

            # Apply cleaning...

            new_rows = len(cleaned_df)

            st.success("✅ Dataset cleaned successfully!")

            new_quality = data_quality(cleaned_df)
            new_score = quality_score(cleaned_df)

            st.metric("✨ New Quality Score", f"{new_score}%")
            st.progress(new_score / 100)

            st.dataframe(cleaned_df, use_container_width=True)

            csv = cleaned_df.to_csv(index=False).encode("utf-8")

            
            st.download_button(
                "⬇ Download Cleaned Dataset",
                csv,
                "cleaned_dataset.csv",
                "text/csv"
            )    
    # --------------------------------------------------
    # AI Insights
    # --------------------------------------------------
    with tab4:
        with tab4:

            st.subheader("🤖 AI Insights")

            # Existing AI Insights
            for insight in insights:
                st.info(f"💡 {insight}")

            st.divider()

            st.subheader("🧠 AI Executive Summary")

            if st.button("Generate AI Summary"):

                with st.spinner("Gemini is analyzing your dataset..."):

                    summary = generate_summary(df, quality, score)

                st.markdown(summary)
        # --------------------------------------------------
        # PDF Report
        # --------------------------------------------------

        

    with tab5:
        st.divider()

        st.subheader("📄 Export Report")

        if st.button("📄 Generate Professional PDF Report"):

            try:

                with st.spinner("Generating PDF report..."):

                    pdf_path = generate_pdf(
                        df=df,
                        quality=quality,
                        score=score,
                        insights=insights
                    )

                with open(pdf_path, "rb") as pdf:

                    st.download_button(
                        label="⬇ Download Report",
                        data=pdf,
                        file_name="ReportFlow_AI_Report.pdf",
                        mime="application/pdf"
                    )

                st.success("✅ PDF generated successfully!")

            except Exception as e:

                st.error(f"PDF Error:\n\n{e}")

except Exception as e:

    st.error(f"Unable to read file.\n\n{e}")

    st.stop()

st.divider()

st.caption(
    "Built with ❤️ using Python • Streamlit • Pandas • Plotly • ReportLab"
)