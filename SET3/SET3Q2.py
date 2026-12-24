import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET3\Crop_Yield_Data.csv")

# Independent and dependent variables
X = df["Fertilizer_kg_ha"]
y = df["Yield_t_ha"]

# Add constant
X = sm.add_constant(X)

# Fit linear model using OLS
model = sm.OLS(y, X).fit()

# Display model summary
print(model.summary())

# Draw regression plot with 95% confidence band
plt.figure(figsize=(8, 5))

sns.regplot(data=df,
            x="Fertilizer_kg_ha",
            y="Yield_t_ha",
            ci=95,
            scatter_kws={"color": "blue"},
            line_kws={"color": "red"})

plt.title("Fertilizer vs Crop Yield")
plt.xlabel("Fertilizer (kg/ha)")
plt.ylabel("Yield (tons/ha)")

plt.show()
