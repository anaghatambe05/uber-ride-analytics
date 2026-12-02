
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("data/uber_cleaned.csv")

# 2. Display first five rows
print("First Five Rows:")
print(df.head())

# 3. Display dataset information
print("\nDataset Information:")
df.info()

# 4. Display total bookings
print("\nTotal Bookings:", len(df))

# 5. Booking Status Analysis
print("\nBooking Status:")
print(df["booking_status"].value_counts())

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="booking_status",
    order=df["booking_status"].value_counts().index
)

plt.title("Booking Status Analysis")
plt.xlabel("Booking Status")
plt.ylabel("Number of Bookings")
plt.xticks(rotation=45)

plt.tight_layout()

# 6. Save graph
plt.savefig("booking_status.png", dpi=300)

# 7. Display graph
plt.show()


# Monthly Booking Trends

monthly_bookings = df.groupby("month")["booking_id"].count()

monthly_bookings = monthly_bookings.sort_index()

plt.figure(figsize=(10, 5))

sns.lineplot(
    x=monthly_bookings.index,
    y=monthly_bookings.values,
    marker="o"
)

plt.title("Monthly Booking Trends")
plt.xlabel("Month")
plt.ylabel("Number of Bookings")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig("monthly_booking_trends.png", dpi=300)
plt.show()



# Monthly Booking Trends

monthly_bookings = df.groupby("month")["booking_id"].count()

monthly_bookings = monthly_bookings.sort_index()

plt.figure(figsize=(10, 5))

sns.lineplot(
    x=monthly_bookings.index,
    y=monthly_bookings.values,
    marker="o"
)

plt.title("Monthly Booking Trends")
plt.xlabel("Month")
plt.ylabel("Number of Bookings")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig("monthly_booking_trends.png", dpi=300)
plt.show()


# Hourly Booking Trends

hourly_bookings = df.groupby("hour")["booking_id"].count()

plt.figure(figsize=(10, 5))

sns.barplot(
    x=hourly_bookings.index,
    y=hourly_bookings.values
)

plt.title("Hourly Booking Trends")
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Bookings")
plt.xticks(range(0, 24))

plt.tight_layout()
plt.savefig("hourly_booking_trends.png", dpi=300)
plt.show()



# Rides by Vehicle Type

vehicle_bookings = df["vehicle_type"].value_counts()

plt.figure(figsize=(10, 5))

sns.barplot(
    x=vehicle_bookings.values,
    y=vehicle_bookings.index
)

plt.title("Rides by Vehicle Type")
plt.xlabel("Number of Bookings")
plt.ylabel("Vehicle Type")

plt.tight_layout()
plt.savefig("rides_by_vehicle_type.png", dpi=300)
plt.show()


# Customer vs Driver Ratings

customer_avg = df["customer_rating"].mean()
driver_avg = df["driver_ratings"].mean()

rating_data = pd.DataFrame({
    "Rating Type": ["Customer Rating", "Driver Rating"],
    "Average Rating": [customer_avg, driver_avg]
})

plt.figure(figsize=(8, 5))

sns.barplot(
    data=rating_data,
    x="Rating Type",
    y="Average Rating"
)

plt.title("Customer vs Driver Ratings")
plt.xlabel("Rating Type")
plt.ylabel("Average Rating")
plt.ylim(0, 5)

plt.tight_layout()
plt.savefig("customer_vs_driver_ratings.png", dpi=300)
plt.show()


# Revenue by Payment Method

payment_revenue = df.groupby("payment_method")["booking_value"].sum()

plt.figure(figsize=(10, 5))

sns.barplot(
    x=payment_revenue.index,
    y=payment_revenue.values
)

plt.title("Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("revenue_by_payment_method.png", dpi=300)
plt.show()



