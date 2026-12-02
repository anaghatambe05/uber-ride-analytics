
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Uber Ride Analytics",
    page_icon="🚕",
    layout="wide"
)

# Dark chart theme
sns.set_theme(
    style="darkgrid",
    rc={
        "figure.facecolor": "#0E1117",
        "axes.facecolor": "#1B1F24",
        "axes.edgecolor": "#30363D",
        "axes.labelcolor": "white",
        "text.color": "white",
        "xtick.color": "white",
        "ytick.color": "white",
        "grid.color": "#30363D"
    }
)

# Dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #1B1F24;
    border: 1px solid #30363D;
    padding: 20px;
    border-radius: 14px;
}
[data-testid="stMetricValue"] {
    color: #00D26A;
}
section[data-testid="stSidebar"] {
    background-color: #171B20;
}
</style>
""", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv("data/uber_cleaned.csv")
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Sidebar filters
st.sidebar.title("Dashboard Filters")

status_options = sorted(df["booking_status"].dropna().unique())
selected_status = st.sidebar.multiselect(
    "Select Booking Status",
    options=status_options,
    default=status_options
)

payment_options = sorted(df["payment_method"].dropna().unique())
selected_payment = st.sidebar.multiselect(
    "Select Payment Method",
    options=payment_options,
    default=payment_options
)

st.sidebar.subheader("Date Filter")

min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered_df = df[
    (df["booking_status"].isin(selected_status)) &
    (df["payment_method"].isin(selected_payment))
].copy()

if len(selected_dates) == 2:
    start_date, end_date = selected_dates
    filtered_df = filtered_df[
        (filtered_df["date"].dt.date >= start_date) &
        (filtered_df["date"].dt.date <= end_date)
    ]

# Dashboard title
st.title("Uber Ride Analytics Dashboard")
st.write("Analyze booking trends, ride patterns and revenue.")

# KPI cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Bookings", f"{len(filtered_df):,}")

with col2:
    completed = (filtered_df["booking_status"] == "Completed").sum()
    st.metric("Completed Rides", f"{completed:,}")

with col3:
    revenue = filtered_df["booking_value"].sum()
    st.metric("Total Revenue", f"₹{revenue:,.0f}")

# First row
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Booking Trends")
    monthly = filtered_df.groupby("month")["booking_id"].count()

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.lineplot(x=monthly.index, y=monthly.values, marker="o", ax=ax)
    ax.set_xlabel("Month")
    ax.set_ylabel("Bookings")
    ax.set_xticks(range(1, 13))
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with col2:
    st.subheader("Hourly Booking Trends")
    hourly = filtered_df.groupby("hour")["booking_id"].count()

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.barplot(x=hourly.index, y=hourly.values, ax=ax)
    ax.set_xlabel("Hour")
    ax.set_ylabel("Bookings")
    ax.set_xticks(range(0, 24, 3))
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

# Second row
col1, col2 = st.columns(2)

with col1:
    st.subheader("Customer vs Driver Ratings")

    ratings = pd.DataFrame({
        "Rating Type": ["Customer Rating", "Driver Rating"],
        "Average Rating": [
            filtered_df["customer_rating"].mean(),
            filtered_df["driver_ratings"].mean()
        ]
    })

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.barplot(data=ratings, x="Rating Type",
                y="Average Rating", ax=ax)
    ax.set_ylim(0, 5)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with col2:
    st.subheader("Revenue by Payment Method")
    payment_revenue = filtered_df.groupby(
        "payment_method"
    )["booking_value"].sum()

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.barplot(x=payment_revenue.index,
                y=payment_revenue.values, ax=ax)
    ax.set_xlabel("Payment Method")
    ax.set_ylabel("Revenue (₹)")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

# Third row
col1, col2 = st.columns(2)

with col1:
    st.subheader("Booking Status Analysis")
    status_counts = filtered_df["booking_status"].value_counts()

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.barplot(x=status_counts.values,
                y=status_counts.index, ax=ax)
    ax.set_xlabel("Bookings")
    ax.set_ylabel("Booking Status")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with col2:
    st.subheader("Rides by Vehicle Type")
    vehicle_counts = filtered_df["vehicle_type"].value_counts()

    fig, ax = plt.subplots(figsize=(6, 3))
    sns.barplot(x=vehicle_counts.values,
                y=vehicle_counts.index, ax=ax)
    ax.set_xlabel("Bookings")
    ax.set_ylabel("Vehicle Type")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

# Download filtered data
st.divider()
st.subheader("Download Data")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="uber_filtered_data.csv",
    mime="text/csv"
)
