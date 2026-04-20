# 📊 Sales Performance Dashboard

A complete end-to-end sales analytics project using Python. Generates KPI summaries, static Matplotlib charts, an interactive Plotly HTML dashboard, and an Excel report — all from synthetic data that mirrors real-world retail scenarios.

---

## 🚀 Live Preview

| Output | Description |
|--------|-------------|
| `sales_dashboard_static.png` | 4-panel Matplotlib figure |
| `sales_dashboard_interactive.html` | Fully interactive Plotly dashboard |
| `sales_report.xlsx` | Multi-sheet Excel report |

---

## 📁 Project Structure

```
1-sales-dashboard/
├── sales_dashboard.py   # Main analysis script
├── requirements.txt     # Python dependencies
└── README.md
```

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/data-analyst-projects.git
cd data-analyst-projects/1-sales-dashboard
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the analysis
```bash
python sales_dashboard.py
```

---

## 📦 Dependencies

```
pandas>=2.0
numpy>=1.24
matplotlib>=3.7
plotly>=5.15
openpyxl>=3.1
```

---

## 🔍 Features

- ✅ **KPI Summary** — Total revenue, profit, margin, target achievement
- ✅ **Monthly Trend** — Actual vs target line chart with fill
- ✅ **Regional Breakdown** — Horizontal bar chart per region
- ✅ **Category Margin** — Bar chart with average line
- ✅ **Heatmap** — Quarterly achievement % per region
- ✅ **Interactive Dashboard** — Plotly: bar+line, donut, bubble, box plots
- ✅ **Excel Export** — 4 sheets: raw data, by region, by category, monthly summary

---

## 🧠 Skills Demonstrated

`Pandas` · `NumPy` · `Matplotlib` · `Plotly` · `Data Wrangling` · `KPI Analysis` · `Dashboard Design` · `Excel Automation`

---

## 📸 Screenshots

> Run the script to generate `sales_dashboard_static.png`

---

## 📄 License

MIT License — free to use, modify, and distribute.
