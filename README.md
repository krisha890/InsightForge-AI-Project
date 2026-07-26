# 📊 InsightForge-AI

> Transform messy datasets into clean, insightful, AI-powered reports in seconds.

InsightForge-AI is a smart data analysis and reporting application built with **Python** and **Streamlit**. It helps users upload CSV datasets, analyze data quality, clean data, visualize trends, generate AI-powered insights, and export professional PDF reports—all through an intuitive web interface.

---

## ✨ Features

### 📂 Upload Dataset
- Upload CSV files instantly
- Automatic dataset preview
- Supports datasets of varying sizes

### 📈 Data Quality Dashboard
- Total Rows & Columns
- Missing Values
- Duplicate Records
- Numeric Columns Count
- Overall Dataset Quality Score

### 📊 Interactive Visualizations
- Statistical Summary
- Correlation Heatmap
- Missing Value Analysis
- Distribution Charts
- Box Plots for Outlier Detection

### 🧹 Data Cleaning Lab
- Remove Duplicate Rows
- Fill Missing Values (Mean)
- Fill Missing Values (Median)
- Drop Missing Rows
- Download Cleaned Dataset

### 🤖 AI Insights
Powered using **OpenRouter AI**

Generates intelligent summaries including:
- Dataset overview
- Data quality observations
- Potential issues
- Recommendations
- Key insights

### 📄 Professional PDF Reports
Generate downloadable reports containing:
- Dataset statistics
- Quality metrics
- AI-generated insights
- Professional formatting

---

# 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Matplotlib
- ReportLab
- OpenRouter API
- dotenv

---

# 📁 Project Structure

```
ReportFlow-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── utils/
│   ├── validator.py
│   ├── charts.py
│   ├── cleaning.py
│   ├── pdf_generator.py
│   └── gemini_summary.py
│
├── assets/
│
└── sample_data/
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/vanshikkkaa/InsightForge-AI.git
```

Move into the project

```bash
cd ReportFlow-AI
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never upload your `.env` file to GitHub.

---

# ▶ Running the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

# 📸 Preview 

<<<<<<< HEAD
=======
- Home
![Home](assets/screenshots/home.png)
- Dashboard
 ![Home](assets/screenshots/dashboard.png)
- Charts
  ![Home](assets/screenshots/analytics.png)
- AI Insights
  ![Home](assets/screenshots/AIinsights.png)
- PDF Report
  ![Home](assets/screenshots/report.png)
- Data Cleaning
  ![Home](assets/screenshots/cleaning.png)
- AI Chat
  ![Home](assets/screenshots/chat.png)
  
>>>>>>> 07a9ac4da5eef44241a5fd511dab6f29c974f555


## 🚀 Live Demo

🌐 **Try ReportFlow AI:** https://reportflow-ai-bezxbsue8ahbpjjqwspidd.streamlit.app/

# 🎯 Future Improvements

- Authentication
- Excel (.xlsx) Support
- Multiple Dataset Comparison
- Automated Report Scheduling
- Cloud Database Integration
- Machine Learning Predictions
- Dark Mode
- Advanced Dashboard Themes

---

# 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

Feel free to fork this repository and submit a Pull Request.

---


# 👩‍💻 Author

**Vanshika Jain**

GitHub:
https://github.com/vanshikkkaa

---

## ⭐ If you found this project helpful, don't forget to star the repository!
