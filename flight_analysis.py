import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# Display dataset
print(df.head())

# Basic statistics
total_flights = len(df)
cancelled = df["Cancelled"].sum()

operated = df[df["Cancelled"] == False]

delayed = operated[
    operated["Delay_Minutes"] >= 15
].shape[0]

average_delay = operated[
    "Delay_Minutes"
].mean()

print("Total Flights:", total_flights)
print("Cancelled Flights:", cancelled)
print("Delayed Flights:", delayed)
print("Average Delay:", average_delay)

# Flight status graph
df["Status"].value_counts().plot(kind="bar")

plt.title("Flight Status Analysis")
plt.xlabel("Status")
plt.ylabel("Number of Flights")
plt.show()

# Airline analysis
airline_data = operated.groupby(
    "Airline"
)["Delay_Minutes"].mean()

airline_data.plot(kind="bar")

plt.title("Average Delay by Airline")
plt.xlabel("Airline")
plt.ylabel("Delay Minutes")
plt.show()

# Weather analysis
weather_data = operated.groupby(
    "Weather"
)["Delay_Minutes"].mean()

weather_data.plot(kind="bar")

plt.title("Weather vs Flight Delay")
plt.xlabel("Weather")
plt.ylabel("Delay Minutes")
plt.show()

# Route analysis
route_data = operated.groupby(
    ["Origin", "Destination"]
)["Delay_Minutes"].mean()

print("Route Delay Analysis:")
print(route_data.sort_values(ascending=False).head(10))

# Monthly analysis
df["Flight_Date"] = pd.to_datetime(df["Flight_Date"])

df["Month"] = df["Flight_Date"].dt.month

monthly_data = df.groupby(
    "Month"
)["Flight_ID"].count()

monthly_data.plot(kind="line", marker="o")

plt.title("Monthly Flight Analysis")
plt.xlabel("Month")
plt.ylabel("Number of Flights")
plt.show()

print("Project Completed Successfully!")
