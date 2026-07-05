import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ----------------------------
# PAGE CONFIGURATION
# ----------------------------
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide"
)
# Load Dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "online_retail.csv"

df = pd.read_csv(DATA_PATH, encoding="ISO-8859-1")

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Sales"] = df["Quantity"] * df["UnitPrice"]
# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.title("🛒 Shopper Spectrum")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📊 Dashboard",
        "👥 Customer Segmentation",
        "📈 Business Insights",
        "ℹ About"
    ]
)
# ----------------------------
# FILTER
# ----------------------------

country_list = ["All"] + sorted(df["Country"].dropna().unique().tolist())

selected_country = st.sidebar.selectbox(
    "🌍 Select Country",
    country_list
)

if selected_country != "All":
    filtered_df = df[df["Country"] == selected_country]
else:
    filtered_df = df
# ---------------------



   # -----------------------
# HOME PAGE
# -----------------------
if page == "🏠 Home":

    st.title("🛒 Shopper Spectrum")
    st.caption("Retail Intelligence Dashboard | Customer Analytics using Machine Learning")

    st.markdown("""
    ## Welcome to Shopper Spectrum

    Shopper Spectrum is a Retail Intelligence Dashboard that transforms retail transaction data into meaningful business insights.
    This project uses **Python, Streamlit, Pandas, Plotly, RFM Analysis, and K-Means Clustering** to help businesses understand customer behaviour and improve decision-making.
    """)

    st.divider()

    # ============================
    # KPI CARDS
    # ============================

    total_sales = df["Sales"].sum()
    total_customers = df["CustomerID"].nunique()
    total_orders = df["InvoiceNo"].nunique()
    total_products = df["StockCode"].nunique()
    total_countries = df["Country"].nunique()
    total_quantity = df["Quantity"].sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Total Revenue",
            f"£{total_sales:,.0f}"
        )

    with col2:
        st.metric(
            "👥 Customers",
            f"{total_customers:,}"
        )

    with col3:
        st.metric(
            "🧾 Orders",
            f"{total_orders:,}"
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric(
            "📦 Products",
            f"{total_products:,}"
        )

    with col5:
        st.metric(
            "🌍 Countries",
            f"{total_countries}"
        )

    with col6:
        st.metric(
            "🛒 Quantity Sold",
            f"{total_quantity:,}"
        )

    st.divider()
    

    # ============================
    # PROJECT FEATURES

    st.markdown("## 🚀 Key Features")

    c1, c2, c3 = st.columns(3)


    with c1:
        st.info("""
### 📊 Interactive Dashboard

✔ Revenue KPIs

✔ Monthly Sales Trend

✔ Country-wise Analysis

✔ Customer Analytics

✔ Interactive Charts
""")

    with c2:
        st.success("""
### 👥 Customer Segmentation

✔ RFM Analysis

✔ K-Means Clustering

✔ Customer Groups

✔ Cluster Insights

✔ Customer Behaviour
""")

    with c3:
        st.warning("""
### 📈 Business Insights

✔ Best Selling Products

✔ Top Customers

✔ Sales by Country

✔ Revenue Analysis

✔ Business Recommendations
""")

    st.divider()

    # ============================
    # MONTHLY SALES PREVIEW
    # ============================

    st.subheader("📈 Monthly Revenue Overview")

    monthly_sales = (
        df
        .set_index("InvoiceDate")
        .resample("ME")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly_sales,
        x="InvoiceDate",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ============================
    # TOP 10 PRODUCTS
    # ============================

    st.subheader("🏆 Top 10 Products")

    top_products = (
        df.groupby("Description")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig2 = px.bar(
        top_products,
        x="Sales",
        y="Description",
        orientation="h",
        color="Sales",
        title="Top Products by Revenue"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ============================
    # TECHNOLOGIES
    # ============================

    st.subheader("🛠 Technologies Used")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        st.success("""
### Programming

✅ Python

✅ Pandas

✅ NumPy
""")

    with tech2:
        st.success("""
### Visualization

✅ Streamlit

✅ Plotly

✅ Matplotlib
""")

    with tech3:
        st.success("""
### Machine Learning

✅ RFM Analysis

✅ K-Means Clustering

✅ Customer Segmentation
""")

    st.divider()

    # ============================
    # BUSINESS VALUE
    # ============================

    st.subheader("💡 Business Value")

    st.markdown("""
- Identify high-value customers using customer segmentation.
- Analyze monthly sales performance.
- Discover top-selling products.
- Compare sales across countries.
- Support data-driven business decisions.
- Improve customer retention using RFM analysis.
""")

    st.divider()

    st.success("✅ Shopper Spectrum provides an end-to-end Retail Intelligence Dashboard for customer analytics, sales analysis, and business decision-making.") 

# ----------------------------

# ----------------------------
# DASHBOARD PAGE
# ----------------------------
elif page == "📊 Dashboard":

    st.title("📊 Shopper Dashboard")
    st.write("Selected Country:", selected_country)
    st.write("Number of Records:", len(filtered_df))

    st.subheader("📦 Quantity Sold by Country")

    country_qty = (
     filtered_df.groupby("Country")["Quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

    fig4 = px.pie(
      country_qty,
      names="Country",
      values="Quantity",
      title="Quantity Distribution"
)

    st.plotly_chart(fig4, use_container_width=True)



    # KPI Cards
    total_sales = (filtered_df["Quantity"] * filtered_df["UnitPrice"]).sum()
    total_orders = filtered_df["InvoiceNo"].nunique()
    total_customers = filtered_df["CustomerID"].nunique()
    total_products = filtered_df["StockCode"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Sales", f"£{total_sales:,.0f}")
    col2.metric("🧾 Orders", total_orders)
    col3.metric("👥 Customers", total_customers)
    col4.metric("📦 Products", total_products)

    st.divider()

    # Top 10 Countries
    country = (
        filtered_df.groupby("Country")["CustomerID"]
        .count()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(

        country,
        x="Country",
        y="CustomerID",
        title="Top 10 Countries by Customers"
    )
    st.plotly_chart(fig, use_container_width=True)
    

    # Monthly Sales Trend
    st.subheader("📈 Monthly Sales Trend")

    monthly_sales = (
        filtered_df
        .set_index("InvoiceDate")
        .resample("ME")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.line(
        monthly_sales,
        x="InvoiceDate",
        y="Sales",
        markers=True,
        title="Monthly Sales"
    )

    st.plotly_chart(fig2, use_container_width=True)
    st.subheader("🏆 Top 10 Products by Revenue")

    top_products = (
      filtered_df.groupby("Description")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

    fig5 = px.bar(
      top_products,
      x="Sales",
      y="Description",
      orientation="h",
      color="Sales",
      title="Top 10 Products"
)

    st.plotly_chart(fig5, use_container_width=True)
    st.divider()

    st.subheader("🌍 Top 10 Countries by Revenue")

    country_sales = (
        filtered_df.groupby("Country")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig6 = px.bar(
        country_sales,
        x="Country",
        y="Sales",
        color="Sales",
        title="Top 10 Countries by Revenue"
    )

    st.plotly_chart(fig6, use_container_width=True)


    # ----------------------------
    # CUSTOMER SEGMENTATION
    # ----------------------------
elif page == "👥 Customer Segmentation":

    st.title("👥 Customer Segmentation Dashboard")

    # Load Cluster File
    RFM_PATH = BASE_DIR / "data" / "rfm_cluster.csv"
    rfm = pd.read_csv(RFM_PATH)

    st.subheader("Dataset Preview")
    st.dataframe(rfm.head())
    st.divider()

    total_customers = len(rfm)
    total_clusters = rfm["Cluster"].nunique()

    col1, col2 = st.columns(2)

    col1.metric("👥 Total Customers", total_customers)
    col2.metric("🎯 Total Clusters", total_clusters)

    st.divider()

    # Cluster Count
    cluster_count = rfm["Cluster"].value_counts().reset_index()
    cluster_count.columns = ["Cluster", "Count"]

    fig = px.bar(
        cluster_count,
        x="Cluster",
        y="Count",
        title="Customer Distribution by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.subheader("🥧 Customer Cluster Distribution")

    fig2 = px.pie(
        cluster_count,
        names="Cluster",
        values="Count",
        title="Customer Distribution by Cluster",
        hole=0.4
    )

    st.plotly_chart(fig2, use_container_width=True)



# ----------------------------
# BUSINESS INSIGHTS
# ----------------------------
elif page == "📈 Business Insights":

    st.title("📈 Business Insights")

    # Top 10 Products by Sales
    st.subheader("🏆 Top 10 Products by Sales")

    top_products = (
        filtered_df.groupby("Description")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_products,
        x="Sales",
        y="Description",
        orientation="h",
        title="Top 10 Products"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.divider()

    st.subheader("💡 Business Recommendations")

    st.success("""
✅ Focus on High-Value Customers

• Reward loyal customers with exclusive offers.
• Increase retention through loyalty programs.
• Promote top-selling products.
• Expand business in high-performing countries.
• Target low-performing customer segments with marketing campaigns.
""")

    # Sales by Country
    st.subheader("🌍 Sales by Country")

    sales_country = (
        filtered_df.groupby("Country")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig2 = px.pie(
        sales_country,
        names="Country",
        values="Sales",
        title="Sales Distribution by Country"
    )

    st.plotly_chart(fig2, use_container_width=True)
# ABOUT
# ----------------------------

elif page == "ℹ About":

    st.title("ℹ About Project")

    st.markdown("""
# 🛒 Shopper Spectrum

### Customer Segmentation using RFM Analysis & K-Means Clustering

---

<h2 style="color:#2E86C1;">👩‍💻 Developed By</h2>

<h1 style="color:#1F618D;">Pallavi Singh</h1>

<h3 style="color:#444444;">Data Analyst</h3>

---

## 🛠 Technologies Used
- Python
- Pandas
- Streamlit
- Plotly Express
- Machine Learning
- RFM Analysis
- K-Means Clustering

---

## 📊 Project Features
✅ Interactive Dashboard  
✅ Country Filter  
✅ KPI Cards  
✅ Monthly Sales Analysis  
✅ Top Selling Products  
✅ Customer Segmentation  
✅ Business Insights  

---

## 🎯 Project Objective

This project analyzes retail transaction data to identify customer segments, visualize sales performance, and provide business insights for better decision-making.

---

### Thank You 😊
""", unsafe_allow_html=True)