import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from filters import (
    filter_by_category,
    filter_by_region,
    filter_by_date,
    filter_by_sales,
    search_products,
)
from charts import (
    sales_by_category,
    sales_by_region,
    sales_over_time,
    sales_histogram,
    sales_vs_profit_scatter,
    sales_box_plot,
    correlation_heatmap,
    monthly_sales_area,
    bubble_chart,
    funnel_chart,
)

st.set_page_config(page_title="Superstore Dashboard", layout="wide")
st.title("📊 Superstore Sales Dashboard")
st.write("This dashboard analyzes Superstore sales, profit, and orders by region, category, and time.")

@st.cache_data
def load_data():
    df = pd.read_csv("data/Sample_Superstore.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=list(df["Region"].unique()),
    default=list(df["Region"].unique()),
    key="region_filter",
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=list(df["Category"].unique()),
    default=list(df["Category"].unique()),
    key="category_filter",
)

st.sidebar.subheader("Date Filter")
start_date = st.sidebar.date_input("Start Date", df["Order Date"].min(), key="start_filter")
end_date = st.sidebar.date_input("End Date", df["Order Date"].max(), key="end_filter")

st.sidebar.subheader("Sales Filter")
sales_range = st.sidebar.slider(
    "Select Sales Range",
    float(df["Sales"].min()),
    float(df["Sales"].max()),
    (float(df["Sales"].min()), float(df["Sales"].max())),
    key="sales_filter",
)

st.sidebar.subheader("Search Filter")
search = st.sidebar.text_input("Search Product Name", "", key="search_filter")

def reset_filters():
    st.session_state["region_filter"] = list(df["Region"].unique())
    st.session_state["category_filter"] = list(df["Category"].unique())
    st.session_state["start_filter"] = df["Order Date"].min()
    st.session_state["end_filter"] = df["Order Date"].max()
    st.session_state["sales_filter"] = (float(df["Sales"].min()), float(df["Sales"].max()))
    st.session_state["search_filter"] = ""

st.sidebar.button("Reset Filters", on_click=reset_filters)

# --- Apply Filters using filters.py ---
filtered = filter_by_region(df, regions)
filtered = filter_by_category(filtered, categories)
filtered = filter_by_date(filtered, start_date, end_date)
filtered = filter_by_sales(filtered, sales_range[0], sales_range[1])
filtered = search_products(filtered, search)

# Empty check so app never crashes
if filtered.empty:
    st.warning("No data matches your selected filters. Click 'Reset Filters' in the sidebar.")
    st.stop()

# --- KPI Cards ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
c2.metric("Total Profit", f"${filtered['Profit'].sum():,.0f}")
c3.metric("Total Orders", f"{filtered['Order ID'].nunique():,}")
c4.metric("Avg Discount", f"{filtered['Discount'].mean() * 100:.1f}%")

st.divider()

# --- Charts (10 Charts Total) ---
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(sales_by_category(filtered), width="stretch")
with col2:
    st.plotly_chart(sales_by_region(filtered), width="stretch")

st.plotly_chart(sales_over_time(filtered), width="stretch")

col3, col4 = st.columns(2)
with col3:
    st.plotly_chart(sales_histogram(filtered), width="stretch")
with col4:
    fig = sales_vs_profit_scatter(filtered)
    st.pyplot(fig)
    plt.close(fig)

col5, col6 = st.columns(2)
with col5:
    fig = sales_box_plot(filtered)
    st.pyplot(fig)
    plt.close(fig)
with col6:
    fig = correlation_heatmap(filtered)
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Advanced Sales & Funnel Analysis")
fig = monthly_sales_area(filtered)
st.pyplot(fig)
plt.close(fig)

col7, col8 = st.columns(2)
with col7:
    fig = bubble_chart(filtered)
    st.pyplot(fig)
    plt.close(fig)
with col8:
    fig = funnel_chart(filtered)
    st.pyplot(fig)
    plt.close(fig)

st.divider()
st.subheader("Filtered Data Preview (Top 100 Rows)")
st.dataframe(filtered.head(100), width="stretch")