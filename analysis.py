import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")

# Show first rows
print("First 5 rows:")
print(df.head())

# Count ticket statuses
print("\nTicket Status Count:")
print(df['Status'].value_counts())

# Create chart
df['Status'].value_counts().plot(kind='bar')
plt.title("Ticket Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")

# Save chart
plt.savefig("status_chart.png")

print("Chart saved as status_chart.png")
