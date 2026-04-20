"""
Sales Performance Dashboard
============================
An interactive sales analysis tool using Pandas, Matplotlib, and Plotly.
Generates KPIs, trend analysis, and an interactive HTML dashboard.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ── 1. GENERATE SYNTHETIC DATA ──────────────────────────────────────────────

np.random.seed(42)

REGIONS    = ["North", "South", "East", "West"]
CATEGORIES = ["Electronics", "Clothing", "Food & Beverage", "Home & Garden", "Sports"]
MONTHS     = pd.date_range("2023-01-01", periods=12, freq="MS")

records = []
for month in MONTHS:
    for region in REGIONS:
        for category in CATEGORIES:
            sales  = np.random.randint(50_000, 500_000)
            target = sales * np.random.uniform(0.8, 1.3)
            units  = np.random.randint(100, 5000)
            cost   = sales * np.random.uniform(0.4, 0.7)
            records.append({
                "Month":    month,
                "Region":   region,
                "Category": category,
                "Sales":    sales,
                "Target":   target,
                "Units":    units,
                "Cost":     cost,
                "Profit":   sales - cost,
            })

df = pd.DataFrame(records)
df["Profit_Margin"] = (df["Profit"] / df["Sales"] * 100).round(2)
df["Achievement"]   = (df["Sales"] / df["Target"] * 100).round(2)


# ── 2. KPI SUMMARY ──────────────────────────────────────────────────────────

def print_kpis(df: pd.DataFrame) -> None:
    total_sales  = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    avg_margin   = df["Profit_Margin"].mean()
    avg_achieve  = df["Achievement"].mean()
    total_units  = df["Units"].sum()

    print("\n" + "=" * 55)
    print("           SALES PERFORMANCE KPI SUMMARY")
    print("=" * 55)
    print(f"  Total Sales Revenue : ${total_sales:>15,.0f}")
    print(f"  Total Profit        : ${total_profit:>15,.0f}")
    print(f"  Avg Profit Margin   : {avg_margin:>14.2f}%")
    print(f"  Target Achievement  : {avg_achieve:>14.2f}%")
    print(f"  Total Units Sold    : {total_units:>15,}")
    print("=" * 55 + "\n")


# ── 3. STATIC MATPLOTLIB CHARTS ─────────────────────────────────────────────

def plot_static_charts(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle("Sales Performance Dashboard 2023", fontsize=18, fontweight="bold", y=1.01)

    # --- Monthly Sales Trend ---
    monthly = df.groupby("Month")[["Sales", "Target"]].sum().reset_index()
    ax = axes[0, 0]
    ax.plot(monthly["Month"], monthly["Sales"],  marker="o", linewidth=2, label="Actual Sales", color="#2563EB")
    ax.plot(monthly["Month"], monthly["Target"], marker="s", linewidth=2, linestyle="--", label="Target", color="#DC2626")
    ax.fill_between(monthly["Month"], monthly["Sales"], alpha=0.1, color="#2563EB")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    ax.set_title("Monthly Sales vs Target", fontweight="bold")
    ax.legend()
    ax.tick_params(axis="x", rotation=45)

    # --- Sales by Region ---
    region_sales = df.groupby("Region")["Sales"].sum().sort_values()
    ax = axes[0, 1]
    colors = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444"]
    bars = ax.barh(region_sales.index, region_sales.values, color=colors)
    ax.bar_label(bars, fmt="$%.0f", padding=5)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    ax.set_title("Total Sales by Region", fontweight="bold")

    # --- Category Profit Margin ---
    cat_margin = df.groupby("Category")["Profit_Margin"].mean().sort_values()
    ax = axes[1, 0]
    cat_colors = ["#6366F1" if v >= cat_margin.mean() else "#F97316" for v in cat_margin]
    bars = ax.bar(cat_margin.index, cat_margin.values, color=cat_colors, edgecolor="white")
    ax.axhline(cat_margin.mean(), color="red", linestyle="--", linewidth=1.5, label=f"Avg: {cat_margin.mean():.1f}%")
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_title("Avg Profit Margin by Category", fontweight="bold")
    ax.tick_params(axis="x", rotation=20)
    ax.legend()

    # --- Quarterly Performance Heatmap ---
    df["Quarter"] = df["Month"].dt.quarter.map({1:"Q1",2:"Q2",3:"Q3",4:"Q4"})
    pivot = df.pivot_table(values="Achievement", index="Region", columns="Quarter", aggfunc="mean")
    ax = axes[1, 1]
    im = ax.imshow(pivot.values, cmap="RdYlGn", aspect="auto", vmin=80, vmax=120)
    ax.set_xticks(range(len(pivot.columns))); ax.set_xticklabels(pivot.columns)
    ax.set_yticks(range(len(pivot.index)));   ax.set_yticklabels(pivot.index)
    for i in range(len(pivot.index)):
        for j in range(len(pivot.columns)):
            ax.text(j, i, f"{pivot.values[i,j]:.0f}%", ha="center", va="center", fontweight="bold")
    plt.colorbar(im, ax=ax, label="Achievement %")
    ax.set_title("Target Achievement Heatmap", fontweight="bold")

    plt.tight_layout()
    plt.savefig("sales_dashboard_static.png", dpi=150, bbox_inches="tight")
    print("✅  Static chart saved → sales_dashboard_static.png")
    plt.show()


# ── 4. INTERACTIVE PLOTLY DASHBOARD ─────────────────────────────────────────

def build_interactive_dashboard(df: pd.DataFrame) -> None:
    monthly = df.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
    region  = df.groupby("Region")["Sales"].sum().reset_index()
    cat_df  = df.groupby("Category")[["Sales", "Profit_Margin"]].agg({"Sales":"sum","Profit_Margin":"mean"}).reset_index()

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Monthly Revenue & Profit", "Sales by Region",
                        "Category Revenue vs Margin", "Sales Distribution"),
        specs=[[{"type":"xy"},{"type":"domain"}],
               [{"type":"xy"},{"type":"xy"}]],
    )

    # Monthly bar + line
    fig.add_trace(go.Bar(x=monthly["Month"], y=monthly["Sales"],  name="Revenue",
                         marker_color="#3B82F6", opacity=0.8), row=1, col=1)
    fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Profit"], name="Profit",
                             line=dict(color="#10B981", width=3), mode="lines+markers"), row=1, col=1)

    # Pie chart
    fig.add_trace(go.Pie(labels=region["Region"], values=region["Sales"],
                         hole=0.4, name="Region"), row=1, col=2)

    # Bubble chart
    fig.add_trace(go.Scatter(x=cat_df["Sales"], y=cat_df["Profit_Margin"],
                             mode="markers+text",
                             text=cat_df["Category"],
                             textposition="top center",
                             marker=dict(size=cat_df["Sales"]/1e5, color="#6366F1", opacity=0.7),
                             name="Category"), row=2, col=1)

    # Box plots by region
    for region_name in REGIONS:
        sub = df[df["Region"] == region_name]
        fig.add_trace(go.Box(y=sub["Profit_Margin"], name=region_name, boxmean=True), row=2, col=2)

    fig.update_layout(
        title=dict(text="📊 Interactive Sales Performance Dashboard 2023",
                   font=dict(size=20, color="#1F2937")),
        height=750,
        template="plotly_white",
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )

    fig.write_html("sales_dashboard_interactive.html")
    print("✅  Interactive dashboard saved → sales_dashboard_interactive.html")
    fig.show()


# ── 5. EXPORT REPORT ────────────────────────────────────────────────────────

def export_report(df: pd.DataFrame) -> None:
    with pd.ExcelWriter("sales_report.xlsx", engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Raw Data", index=False)
        df.groupby("Region")[["Sales","Profit","Units"]].sum().to_excel(writer, sheet_name="By Region")
        df.groupby("Category")[["Sales","Profit_Margin"]].mean().to_excel(writer, sheet_name="By Category")
        df.groupby("Month")[["Sales","Target","Profit"]].sum().to_excel(writer, sheet_name="Monthly Summary")
    print("✅  Excel report saved → sales_report.xlsx")


# ── MAIN ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print_kpis(df)
    plot_static_charts(df)
    build_interactive_dashboard(df)
    export_report(df)
    print("\n🎉 All outputs generated successfully!\n")
