
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV dataset
file_path = r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET1\1_EV_Charging_Sessions.csv"

df = pd.read_csv(file_path)

# Calculate Cost per kWh
df['Cost_per_kWh'] = df['Cost_Rs'] / df['Energy_kWh']

print("Cost per kWh for each session:")
print(df[['Session_ID', 'Station_City', 'Cost_per_kWh']])

# Calculate average cost for each city
city_cost = df.groupby('Station_City')['Cost_per_kWh'].mean()

# Sort values in descending order
city_cost = city_cost.sort_values(ascending=False)

print("\nAverage Cost per kWh by City:")
print(city_cost)

# Create Cleveland Dot Plot
plt.figure(figsize=(8, 5))

plt.hlines(
    y=city_cost.index,
    xmin=0,
    xmax=city_cost.values,
    color='gray'
)

plt.plot(
    city_cost.values,
    city_cost.index,
    'o',
    color='blue',
    markersize=9
)

plt.title('Average Cost per kWh by City')
plt.xlabel('Average Cost (Rs/kWh)')
plt.ylabel('Station City')

plt.grid(axis='x')
plt.tight_layout()

# Display graph
plt.show()

print("\nExperiment 3 completed successfully")
