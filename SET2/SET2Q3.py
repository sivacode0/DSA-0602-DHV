import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET2\2_Air_Quality_Index.csv")

# Define category order
categories = ["Good", "Satisfactory", "Poor", "Very Poor", "Severe"]

# Convert AQI Category into ordered categorical
df["AQI Category"] = pd.Categorical(
    df["AQI Category"],
    categories=categories,
    ordered=True
)

# Count readings in each category
counts = df["AQI Category"].value_counts().sort_index()

# Draw bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=counts.index,
    y=counts.values,
    hue=counts.index,
    palette="Reds",
    legend=False
)

plt.title("Number of Readings in Each AQI Category")
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")

plt.show()

# Display AQI Category by Month
print("AQI Category by Month:")
print(pd.crosstab(df["Month"], df["AQI Category"]))
