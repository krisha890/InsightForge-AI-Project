import streamlit as st
import numpy as np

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
import plotly.graph_objects as go
from utils.dataset_chat import ask_dataset

import os
from dotenv import load_dotenv

load_dotenv()

def load_css():
    with open("assets/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

API_KEY = os.getenv("OPENROUTER_API_KEY")
print("app key:" ,API_KEY)

st.set_page_config(
    page_title="InsightForge-AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "summary" not in st.session_state:
    st.session_state.summary = ""

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------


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

def analytics_card(title, description):
    st.markdown(f"""
    <div class="analytics-card">
        <div class="analytics-title">{title}</div>
        <div class="analytics-sub">{description}</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
<div class="sidebar-logo">

<div class="sidebar-title">
📊 InsightForge-AI
</div>

<div class="sidebar-sub">
AI-Powered Data Analytics
</div>

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="sidebar-card">

### ✨ Features

✅ Data Quality Check

🤖 AI Insights

📈 Interactive Charts

🧹 Data Cleaning

💬 AI Chat

📄 PDF Reports

</div>
""", unsafe_allow_html=True)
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

st.markdown("""
<div class="hero">

<div style="font-size:58px;margin-bottom:10px;">
📊
</div>

<h1>InsightForge AI</h1>

<p style="font-size:22px;font-weight:500;margin-top:10px;">
AI-Powered Data Analytics Platform
</p>

<p style="
font-size:17px;
max-width:720px;
margin:auto;
margin-top:18px;
line-height:1.7;
opacity:.92;
">
Upload your datasets, uncover meaningful insights, generate professional reports,
and chat with AI — all from one beautiful dashboard.
</p>

<div style="
display:flex;
justify-content:center;
gap:12px;
margin-top:28px;
flex-wrap:wrap;
">

<span class="hero-pill">📂 Upload</span>

<span class="hero-pill">📈 Analyze</span>

<span class="hero-pill">🤖 AI Insights</span>

<span class="hero-pill">📄 Reports</span>

</div>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Upload Dataset
# --------------------------------------------------

st.markdown(
    '<div class="section-title">📂 Upload Your Dataset</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=["csv", "xlsx"]
    )

if uploaded_file:

    st.success("✅ Dataset uploaded successfully!")

    st.caption(uploaded_file.name)

st.markdown("---")

st.metric(
    "Dataset Loaded",
    "✅ Ready"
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

    tab1, tab2, tab3, tab4, tab5, tab6= st.tabs([
    "📊 Dashboard",
    "📈 Analytics",
    "🧹 Clean data",
    "🤖 AI Insights",
    "📄 Report",
    "💬 AI Chat"
])

    st.success("Dataset uploaded successfully! 🎉")

    # --------------------------------------------------
    # Data Quality Dashboard
    # --------------------------------------------------
    with tab1:
        st.markdown("""
<div style="margin-bottom:25px;">
<h2 style="
margin-bottom:6px;
color:#312E81;
font-size:34px;
font-weight:700;
">
📋 Dataset Overview
</h2>

<p style="
color:#64748B;
font-size:17px;
margin-top:0;
">
A quick snapshot of your dataset's structure and quality.
</p>

</div>
""", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">📄</div>
                <div class="kpi-title">Rows</div>
                <div class="kpi-value">{quality["rows"]}</div>
                <div class="kpi-sub">Dataset Records</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">📑</div>
                <div class="kpi-title">Columns</div>
                <div class="kpi-value">{quality["columns"]}</div>
                <div class="kpi-sub">Available Features</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">⭐</div>
                <div class="kpi-title">Quality</div>
                <div class="kpi-value">{score}%</div>
                <div class="kpi-sub">Dataset Health</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        col4, col5, col6 = st.columns(3)

        with col4:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">⚠</div>
                <div class="kpi-title">Missing</div>
                <div class="kpi-value">{quality["missing"]}</div>
                <div class="kpi-sub">Missing Values</div>
            </div>
            """, unsafe_allow_html=True)

        with col5:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">🔁</div>
                <div class="kpi-title">Duplicates</div>
                <div class="kpi-value">{quality["duplicates"]}</div>
                <div class="kpi-sub">Duplicate Rows</div>
            </div>
            """, unsafe_allow_html=True)

        with col6:
             st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🔢</div>
            <div class="kpi-title">Numeric</div>
            <div class="kpi-value">{quality["numeric"]}</div>
            <div class="kpi-sub">Numeric Columns</div>
        </div>
        """, unsafe_allow_html=True)

        # Add a little spacing
        st.markdown("<br>", unsafe_allow_html=True)

        # Dataset status
        status_color = "#16a34a"
        status_icon = "✅"
        status_text = "Dataset Ready"

        if score < 90:
            status_color = "#2563eb"
            status_icon = "ℹ️"
            status_text = "Analysis Ready"

        if score < 70:
            status_color = "#ca8a04"
            status_icon = "⚠️"
            status_text = "Needs Attention"

        if score < 50:
            status_color = "#dc2626"
            status_icon = "❌"
            status_text = "Cleaning Required"

        st.markdown(f"""
<div style="
background:linear-gradient(135deg,#ffffff,#fafbff);
padding:28px;
border-radius:24px;
border-left:8px solid {status_color};
box-shadow:0 12px 30px rgba(0,0,0,.08);
margin-top:25px;
display:flex;
align-items:center;
justify-content:space-between;
">

<div>

<h2 style="margin:0;color:{status_color};">
{status_icon} {status_text}
</h2>

<p style="
margin-top:10px;
color:#64748B;
font-size:16px;
">
Your dataset achieved an overall quality score of
<b style="color:#312E81;">{score}%</b>.
</p>

</div>

<div style="
font-size:54px;
font-weight:800;
color:{status_color};
">
{score}%
</div>

</div>
""", unsafe_allow_html=True)
            # --------------------------------------------------
            # Quality Score
            # --------------------------------------------------

        left,right = st.columns([2,1])

        with left:

            gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                number={"suffix":"%","font":{"size":40}},
                title={"text":"Dataset Quality"},
                gauge={
                    "axis":{"range":[0,100]},
                    "bar":{"color":"#6C63FF"},
                    "steps":[
                        {"range":[0,50],"color":"#FECACA"},
                        {"range":[50,80],"color":"#FDE68A"},
                        {"range":[80,100],"color":"#BBF7D0"}
                    ]
                }
            ))

            gauge.update_layout(
                height=350,
                margin=dict(l=10,r=10,t=40,b=10),
                paper_bgcolor="white"
            )

            st.plotly_chart(gauge, width="stretch")

        with right:

            missing = quality["missing"]
            duplicates = quality["duplicates"]

            st.markdown(f"""
            <div style="
            background:white;
            padding:28px;
            border-radius:20px;
            box-shadow:0 8px 20px rgba(0,0,0,.08);
            height:350px;
            ">

            <h2>✅ Dataset Status</h2>

            <hr>

            <p style="font-size:18px;">
            <b>Quality Score:</b> {score}%
            </p>

            <p>✔ Missing Values: {missing}</p>

            <p>✔ Duplicate Rows: {duplicates}</p>

            <p>✔ Numeric Columns: {quality["numeric"]}</p>

            <hr>

            <h4 style="color:#16a34a;">
            🚀 Ready for Analysis
            </h4>

            </div>
            """,unsafe_allow_html=True)

            st.progress(score / 100)

            

        #DATASET PREVIEW
        st.divider()

        with st.expander("👀 Dataset Preview", expanded=True):
                st.dataframe(df, width="stretch")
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

        st.dataframe(df.describe(), width="stretch")

        st.divider()

        st.subheader("📊 Interactive Charts")

        interactive_chart(df)
        # heatmap
        st.divider()

        analytics_card(
    "🔥 Correlation Heatmap",
    "Discover relationships between your numeric features."
)

        heatmap = correlation_heatmap(df)

        if heatmap:
            st.plotly_chart(heatmap, width="stretch")
        else:
            st.info("Not enough numeric columns.")
                #missing values
        st.divider()


        analytics_card(
    "📉 Missing Values",
    "Quickly identify incomplete columns in your dataset."
)
        missing_chart = missing_values_chart(df)

        if missing_chart:
            st.plotly_chart(missing_chart, width="stretch")
        else:
            st.success("No missing values found!")

        #Distribution chart
        st.divider()

        analytics_card(
    "📊 Distribution",
    "Understand the distribution of the selected feature."
)

        histogram = distribution_chart(df, selected_col)

        if histogram:
            st.plotly_chart(histogram, width="stretch")

        st.divider()

        analytics_card(
    "📦 Outlier Detection",
    "Identify unusual values that may affect your analysis."
)

        box = box_plot(df, selected_col)

        if box:
            st.plotly_chart(box, width="stretch")
        else:
            st.info("No numeric columns available.")

        st.divider()

        st.subheader("🤖 AI Recommendations")
        numeric_df = df.select_dtypes(include="number")

        recommendations = []

        # Missing values
        if quality["missing"] == 0:
            recommendations.append("✅ No missing values detected. Your dataset is clean.")
        else:
            recommendations.append(f"⚠ Dataset contains {quality['missing']} missing values. Consider handling them before analysis.")

        # Duplicates
        if quality["duplicates"] == 0:
            recommendations.append("✅ No duplicate rows found.")
        else:
            recommendations.append(f"⚠ Found {quality['duplicates']} duplicate rows.")

        # Correlation
        if numeric_df.shape[1] > 1:
            
            corr = numeric_df.corr().abs()

            upper = corr.where(~np.eye(corr.shape[0], dtype=bool))

            max_corr = upper.max().max()

            if max_corr > 0.8:
                recommendations.append(
                    f"📈 Strong correlation detected ({max_corr:.2f}). Consider feature selection before Machine Learning."
                )

        # Dataset size
        recommendations.append(
            f"📊 Dataset contains {len(df)} rows and {len(df.columns)} columns."
        )

        # ML readiness
        if score >= 80:
            recommendations.append("🚀 Dataset is suitable for Machine Learning.")
        else:
            recommendations.append("🛠 Improve dataset quality before training ML models.")

        st.markdown("""
        <div class="analytics-card">

        <div class="analytics-title">
        🤖 AI Recommendations
        </div>

        <div class="analytics-sub">
        Based on your dataset analysis, here are some intelligent recommendations.
        </div>

        </div>
        """, unsafe_allow_html=True)

        for rec in recommendations:

            if rec.startswith("✅"):
                color = "#16A34A"

            elif rec.startswith("⚠"):
                color = "#F59E0B"

            elif rec.startswith("🚀"):
                color = "#4F46E5"

            elif rec.startswith("🛠"):
                color = "#DC2626"

            else:
                color = "#2563EB"

            st.markdown(f"""
            <div style="
                background:white;
                padding:18px;
                border-radius:18px;
                border-left:6px solid {color};
                margin-bottom:14px;
                box-shadow:0 6px 18px rgba(0,0,0,.06);
            ">
                {rec}
            </div>
            """, unsafe_allow_html=True)

        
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

            st.dataframe(cleaned_df, width="stretch")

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

            
            # Existing AI Insights
            for insight in insights:
                st.info(f"💡 {insight}")

            st.divider()

            st.subheader("🧠 AI Executive Summary")

            if st.button("Generate AI Summary"):

                with st.spinner("Gemini is analyzing your dataset..."):

                    st.session_state.summary = generate_summary(df,quality, score)

            if "summary" in st.session_state:

                st.markdown("""
<div style="
background:white;
padding:25px;
border-radius:20px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
border-left:8px solid #4F46E5;
margin-top:20px;
">
<h2>🤖 Executive AI Summary</h2>
</div>
""", unsafe_allow_html=True)

            st.markdown(st.session_state.summary)     

                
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
    with tab6:

        st.markdown("""
<div class="hero">

<h1>🤖 AI Data Assistant</h1>

<p>
Chat with your dataset using natural language.
Get summaries, insights, trends, recommendations and answers instantly.
</p>

</div>
""", unsafe_allow_html=True)

        col1, col2 = st.columns([6,1])

        with col2:
            if st.button(
            "🗑️ Clear Chat",
            type="secondary"
        ):
                st.session_state.messages = []
                st.rerun()

         # Initialize chat history
         
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        

        if len(st.session_state.messages) == 0:

            st.markdown("""
<div class="analytics-card">

<div class="analytics-title">
👋 Welcome!
</div>

<div class="analytics-sub">
I can understand your dataset and answer questions in plain English.
</div>

<br>

### 💡 Try asking

- 📊 Summarize this dataset

- 📈 Which column has the highest variance?

- ⚠ Which columns contain missing values?

- 🤖 Is this dataset ready for Machine Learning?

- 📉 Explain the statistics

- 💡 Give preprocessing recommendations

</div>
""", unsafe_allow_html=True)

       
        # Show previous conversation
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        prompt = st.chat_input(
    "💬 Ask ReportFlow AI anything about your dataset..."
        )
        if prompt:

            # Show user message
            st.session_state.messages.append(
                {"role": "user", "content": prompt}
            )

            with st.chat_message("user", avatar="👩"):
                st.markdown(prompt)

            with st.chat_message("assistant", avatar="🤖"):

                with st.spinner("🧠 Thinking... Analyzing your dataset..."):
                    answer = ask_dataset(df, prompt)

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )
except Exception as e:

    st.exception(e)

    st.stop()

st.divider()

st.markdown("""
<div style="
text-align:center;
color:#94A3B8;
padding:20px;
font-size:15px;
">

Made with ❤️ using Streamlit • Pandas • Plotly • OpenRouter

<br><br>

© 2026 ReportFlow AI

</div>
""", unsafe_allow_html=True)