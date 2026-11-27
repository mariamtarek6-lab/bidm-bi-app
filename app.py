import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Supermarket Dashboard", layout="wide")
# Pink color palette for all Plotly charts
px.defaults.color_discrete_sequence = ["#E91E63", "#F48FB1", "#AD1457", "#F8BBD0"]
px.defaults.template = "plotly_white"

@st.cache_data
def load_data():
    data = pd.read_csv("data/supermarket_sales.csv")
    data["Date"] = pd.to_datetime(data["Date"], format="%m/%d/%Y")
    return data

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

all_branches = sorted(df["Branch"].unique())
all_products = sorted(df["Product line"].unique())
all_customers = sorted(df["Customer type"].unique())

branches = st.sidebar.multiselect("Branch", all_branches, default=all_branches)
products = st.sidebar.multiselect("Product line", all_products, default=all_products)
customers = st.sidebar.multiselect("Customer type", all_customers, default=all_customers)

filtered = df[
    df["Branch"].isin(branches)
    & df["Product line"].isin(products)
    & df["Customer type"].isin(customers)
]

# Handle the empty-filter case
if filtered.empty:
    st.warning("No data matches the selected filters. Please adjust them.")
    st.stop()

st.title("Supermarket Sales Dashboard")

# KPI calculations
total_revenue = filtered["Total"].sum()
avg_invoice = filtered["Total"].mean()
total_qty = filtered["Quantity"].sum()
avg_rating = filtered["Rating"].mean()

overall_avg_invoice = df["Total"].mean()
overall_avg_rating = df["Rating"].mean()

# KPI cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"{total_revenue:,.0f}")
col2.metric(
    "Average Invoice",
    f"{avg_invoice:,.2f}",
    delta=f"{avg_invoice - overall_avg_invoice:,.2f} vs all data",
)
col3.metric("Items Sold", f"{total_qty:,}")
col4.metric(
    "Average Rating",
    f"{avg_rating:.2f}",
    delta=f"{avg_rating - overall_avg_rating:.2f} vs all data",
)
st.subheader("Revenue Trend")

daily = filtered.groupby("Date", as_index=False)["Total"].sum()

fig_trend = px.line(
    daily,
    x="Date",
    y="Total",
    markers=True,
    title="Daily Revenue Trend",
    labels={"Total": "Revenue", "Date": "Date"},
)
st.plotly_chart(fig_trend, width="stretch")
st.subheader("Revenue by Product Line")

by_product = (
    filtered.groupby(["Product line", "Branch"], as_index=False)["Total"]
    .sum()
)

fig_compare = px.bar(
    by_product,
    x="Product line",
    y="Total",
    color="Branch",
    barmode="group",
    title="Total Revenue by Product Line and Branch",
    labels={"Total": "Revenue"},
)
st.plotly_chart(fig_compare, width="stretch")
st.subheader("Price vs Customer Rating")

if len(filtered) < 3:
    st.info("Not enough data points to draw the relationship chart.")
else:
    fig_rel = px.scatter(
        filtered,
        x="Unit price",
        y="Rating",
        color="Customer type",
        opacity=0.6,
        trendline="ols",
        trendline_scope="overall",
        title="Unit Price vs Rating",
    )
    st.plotly_chart(fig_rel, width="stretch")
    st.subheader("Automatic Insight")

top_product = filtered.groupby("Product line")["Total"].sum().idxmax()
corr = filtered["Unit price"].corr(filtered["Rating"])

if pd.isna(corr):
    relation = "there is not enough data to measure the price-rating relationship"
elif abs(corr) < 0.1:
    relation = "price has almost no relationship with customer rating"
elif corr > 0:
    relation = "higher prices tend to come with higher ratings"
else:
    relation = "higher prices tend to come with lower ratings"

st.markdown(
    f"""
    <div style="background-color:#FCE4EC; border-left:6px solid #E91E63;
                padding:16px; border-radius:8px; color:#262730;">
        Top product line by revenue: <b>{top_product}</b>.
        In this selection, {relation} (correlation = {corr:.2f}).
    </div>
    """,
    unsafe_allow_html=True,
)
st.subheader("Download Data")

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download filtered data as CSV",
    data=csv_data,
    file_name="filtered_supermarket_sales.csv",
    mime="text/csv",
)