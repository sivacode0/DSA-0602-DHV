import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET2\2_Air_Quality_Index.csv")

# Rename column
df.rename(columns={"PM2 5": "PM2_5"}, inplace=True)

# Create heatmap data
heatmap_data = df.set_index("Station")[["PM2_5", "PM10", "NO2"]]

# Draw heatmap
plt.figure(figsize=(8, 5))

sns.heatmap(heatmap_data,
            annot=True,
            cmap="viridis",
            fmt="d")

# Add title and labels
plt.title("Pollutant Levels Heatmap")
plt.xlabel("Pollutants")
plt.ylabel("Stations")

plt.show()
