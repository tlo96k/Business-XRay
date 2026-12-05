
import streamlit as st
import pandas as pd
import plotly.express as px

# Application configuration
st.set_page_config(
    page_title="Business X-Ray",
    page_icon="📊",
    layout="wide"
)

# Application title
st.title("🔍 Business X-Ray")
st.subheader("Intelligent Business Analytics Platform")

st.write(
    "Discover business performance, understand customer "
    "behavior, and uncover opportunities using data analytics."
)

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.selectbox(
    "Choose a section",
    ["Overview", "Sales Analytics", "Customer Analytics"]
)

# Main dashboard
if page == "Overview":

    st.header("Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", "$125,400", "+12%")
    col2.metric("Total Orders", "2,450", "+8%")
    col3.metric("Total Customers", "1,820", "+5%")

    # Sample sales data
    sales_data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Revenue": [12000, 15000, 14000, 19000, 22000, 25400]
    })

    st.subheader("Monthly Revenue")

    fig = px.bar(
        sales_data,
        x="Month",
        y="Revenue",
        title="Monthly Revenue Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "Sales Analytics":

    st.header("Sales Analytics")
    st.info("Sales analysis features are coming next.")

elif page == "Customer Analytics":

    st.header("Customer Analytics")
    st.info("Customer analysis features are coming next.")

st.sidebar.divider()
st.sidebar.caption("Business X-Ray | Version 0.1")
