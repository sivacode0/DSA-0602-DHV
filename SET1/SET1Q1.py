
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read your CSV dataset
file_path = r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET1\1_EV_Charging_Sessions.csv"

df = pd.read_csv(file_path)

# Extract required columns
hours = df['Start_Hour']
energy = df['Energy_kWh']

# Convert hours into radians for polar chart
angles = 2 * np.pi * hours / 24

# Create two charts
fig = plt.figure(figsize=(12, 5))

# 1. Radial Bar Chart
ax1 = fig.add_subplot(1, 2, 1, projection='polar')

ax1.bar(angles, energy, width=0.4, color='skyblue')

ax1.set_title('Radial Bar Chart')
ax1.set_theta_zero_location('N')
ax1.set_theta_direction(-1)

# 2. Cartesian Bar Chart
ax2 = fig.add_subplot(1, 2, 2)

ax2.bar(hours, energy, color='orange', width=1.2)

ax2.set_title('Cartesian Bar Chart')
ax2.set_xlabel('Start Hour')
ax2.set_ylabel('Energy (kWh)')
ax2.set_xticks(hours)
ax2.grid(axis='y')

# Display charts
plt.tight_layout()
plt.show()

print("Experiment 1 completed successfully")
