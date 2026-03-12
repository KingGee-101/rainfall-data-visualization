import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/Rainfall_data.csv")

# Create date column
df['Date'] = pd.to_datetime(df[['Year', 'Month']].assign(DAY=1))
df = df.sort_values('Date')

# -----------------------------
# 1. Line Chart — Rainfall Over Time
# -----------------------------
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Precipitation'])
plt.title("Rainfall Over Time")
plt.xlabel("Date")
plt.ylabel("Precipitation")

plt.savefig("plots/rainfall_over_time.png")
plt.close()

# Find highest rainfall
max_rainfall = df.loc[df['Precipitation'].idxmax()]
print("Highest Rainfall Record:")
print(max_rainfall)

# -----------------------------
# 2. Temperature vs Rainfall
# -----------------------------
fig, ax1 = plt.subplots(figsize=(12,6))

ax1.set_xlabel("Date")
ax1.set_ylabel("Rainfall", color='blue')
ax1.plot(df['Date'], df['Precipitation'], color='blue')

ax2 = ax1.twinx()
ax2.set_ylabel("Temperature", color='red')
ax2.plot(df['Date'], df['Temperature'], color='red')

plt.title("Temperature vs Rainfall Over Time")

plt.savefig("plots/temperature_vs_rainfall.png")
plt.close()

# -----------------------------
# 3. Average Monthly Rainfall
# -----------------------------
monthly_avg = df.groupby("Month")["Precipitation"].mean()

plt.figure(figsize=(10,6))
monthly_avg.plot(kind='bar')

plt.title("Average Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Average Rainfall")

plt.savefig("plots/monthly_rainfall.png")
plt.close()

print("\nAverage Monthly Rainfall:")
print(monthly_avg)

# -----------------------------
# 4. Scatter Plot
# -----------------------------
plt.figure(figsize=(8,6))

sns.scatterplot(
    x=df['Precipitation'],
    y=df['Temperature']
)

plt.title("Rainfall vs Temperature")
plt.xlabel("Rainfall")
plt.ylabel("Temperature")

plt.savefig("plots/rainfall_vs_temperature.png")
plt.close()