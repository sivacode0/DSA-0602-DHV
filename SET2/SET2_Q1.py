import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET2\2_Air_Quality_Index.csv")

# Rename column
df.rename(columns={"PM2 5": "PM2_5"}, inplace=True)

# Convert wide format into long format
melted = pd.melt(df,
                 id_vars=["City", "Station", "Month", "AQI Category"],
                 value_vars=["PM2_5", "PM10", "NO2"],
                 var_name="Pollutant",
                 value_name="Level")

print(melted)

# Draw grouped bar chart
plt.figure(figsize=(10, 5))

sns.barplot(data=melted,
            x="Station",
            y="Level",
            hue="Pollutant")

# Add dashed reference line at 60
plt.axhline(60, color="red", linestyle="--",
            label="Reference Line (60)")

plt.title("Pollutant Levels by Station")
plt.xlabel("Station")
plt.ylabel("Pollutant Level")
plt.legend()
plt.tight_layout()
plt.show()

# Identify stations exceeding 60
print("Stations exceeding 60:")

for station in df["Station"]:
    values = df[df["Station"] == station][["PM2_5", "PM10", "NO2"]]

    if (values > 60).any().any():
        print(station)
