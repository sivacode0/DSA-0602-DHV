import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET3\Crop_Yield_Data.csv")

# Create scatter plot
plt.figure(figsize=(9, 5))

sns.scatterplot(data=df,
                x="Rainfall_mm",
                y="Yield_t_ha",
                hue="Crop",
                style="Irrigation",
                s=100)

# Add LOWESS smoothing curve
lowess = sm.nonparametric.lowess(
    df["Yield_t_ha"],
    df["Rainfall_mm"],
    frac=0.8
)

plt.plot(lowess[:, 0], lowess[:, 1],
         color="red",
         linewidth=2,
         label="LOWESS Curve")

# Add title and labels
plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (tons per hectare)")
plt.legend()

plt.show()
