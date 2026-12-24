
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read CSV dataset
file_path = r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET1\1_EV_Charging_Sessions.csv"

df = pd.read_csv(file_path)

# Create the Violin Plot
plt.figure(figsize=(8, 5))

sns.violinplot(
    data=df,
    x='Charger_Type',
    y='Duration_min',
    inner='quartile',
    cut=0
)

# Add Strip Plot
sns.stripplot(
    data=df,
    x='Charger_Type',
    y='Duration_min',
    color='black',
    jitter=True,
    size=7
)

# Add title and labels
plt.title('Charging Duration: Fast vs Slow Chargers')
plt.xlabel('Charger Type')
plt.ylabel('Duration (Minutes)')

# Display graph
plt.tight_layout()
plt.show()

# Calculate median duration
print("Median Charging Duration:")
print(df.groupby('Charger_Type')['Duration_min'].median())

print("\nExperiment 2 completed successfully")
