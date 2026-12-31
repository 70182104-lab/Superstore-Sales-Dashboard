import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

plt.style.use("dark_background")

PALETTE = ["#6F42C1", "#007BFF", "#0DCAF0", "#17A2B8"]
sns.set_palette(PALETTE)

# 1. Bar Chart (Plotly)
def sales_by_category(df):
    data = df.groupby("Category")["Sales"].sum().reset_index()
    fig = px.bar(
        data, x="Category", y="Sales",
        color="Category", color_discrete_sequence=PALETTE,
        title="Total Sales by Category"
    )
    return fig

# 2. Pie Chart (Plotly)
def sales_by_region(df):
    fig = px.pie(
        df, names="Region", values="Sales",
        color_discrete_sequence=PALETTE,
    )
    return fig

# 3. Line Chart (Plotly)
def sales_over_time(df):
    monthly = df.groupby(df["Order Date"].dt.to_period("M").astype(str))["Sales"].sum().reset_index()
    fig = px.line(
        monthly, x="Order Date", y="Sales",
        markers=True, color_discrete_sequence=["#6F42C1"],
        title="Monthly Sales Trend"
    )
    fig.update_layout(xaxis_title="Month", yaxis_title="Total Sales ($)")
    return fig

# 4. Histogram (Plotly)
def sales_histogram(df):
    filtered_sales = df[df["Sales"] <= 1000]
    fig = px.histogram(
        filtered_sales, x="Sales", nbins=30,
        color_discrete_sequence=["#007BFF"],
        title="Sales Distribution (Orders up to $1,000)"
    )

    fig.update_layout(xaxis_title="Sales ($)", yaxis_title="Order Count")
    return fig

# 5. Scatter Plot (Seaborn)
def sales_vs_profit_scatter(df):
    fig, ax = plt.subplots(figsize=(7,4))
    sns.scatterplot(data=df, x="Sales", y="Profit", hue="Category", ax=ax, palette=PALETTE[:3])
    ax.set_title("Sales vs Profit by Category")
    ax.set_xlabel("Sales ($)")
    ax.set_ylabel("Profit ($)")
    plt.tight_layout()
    return fig

# 6. Box Plot (Seaborn)
def sales_box_plot(df):
    fig, ax = plt.subplots(figsize=(7,4))
    sns.boxplot(data=df, x="Category", y="Sales", hue="Category", ax=ax, showfliers=False, palette=PALETTE[:3], legend=False)
    ax.set_ylim(0, 1000)
    ax.set_title("Sales Distribution by Category (Box Plot)")
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales ($)")
    plt.tight_layout()
    return fig

# 7. Correlation Heatmap (Seaborn)
def correlation_heatmap(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    corr = df[["Sales", "Quantity", "Discount", "Profit"]].corr()
    sns.heatmap(corr, annot=True, cmap="mako_r", fmt=".2f", vmin=-0.6, ax=ax)
    ax.set_title("Correlation Heatmap")
    plt.tight_layout()
    return fig

# 8. Area Chart (Matplotlib)
def monthly_sales_area(df):
    monthly_sales = df.set_index("Order Date").resample("ME")["Sales"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.fill_between(monthly_sales["Order Date"], monthly_sales["Sales"], alpha=0.4, color="#0DCAF0")
    ax.plot(monthly_sales["Order Date"], monthly_sales["Sales"], color="#6F42C1", linewidth=2)
    ax.set_title("Cumulative Monthly Sales (Area Chart)")
    ax.set_xlabel("Order Date")
    ax.set_ylabel("Total Sales ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig

# 9. Bubble Chart (Seaborn) - fixed palette warning
def bubble_chart(df):
    data = df.groupby(["Sub-Category", "Category"]) [["Sales", "Profit", "Quantity"]].sum().reset_index()
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.scatterplot(
        data=data, x="Sales", y="Profit",
        size="Quantity", hue="Category",
        sizes=(50, 500), ax=ax, palette=PALETTE[:3]
    )
    ax.set_title("Bubble Chart: Sales vs Profit by Sub-Category")
    ax.set_xlabel("Total Sales ($)")
    ax.set_ylabel("Total Profit ($)")
    plt.tight_layout()
    return fig

# 10. Funnel Chart (Matplotlib)
def funnel_chart(df):
    data = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(data.index, data.values, left=-data.values / 2, color=PALETTE[:3])
    ax.invert_yaxis()
    ax.set_title("Funnel Chart: Total Sales by Category")
    ax.set_xlabel("Sales Volume ($)")
    ax.set_ylabel("Category")
    ax.set_xticks([])
    for i, val in enumerate(data.values):
        ax.text(0, i, f"${val:,.0f}", ha="center", va="center", color="white", fontweight="bold")
        plt.tight_layout()
        return fig 
