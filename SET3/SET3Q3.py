import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\siva sai\OneDrive\Desktop\DHV\SET3\Crop_Yield_Data.csv")

# Draw boxplot
plt.figure(figsize=(8, 5))

sns.boxplot(data=df,
            x="Irrigation",
            y="Yield_t_ha",
            showmeans=True)

# Add title and labels
plt.title("Crop Yield by Irrigation")
plt.xlabel("Irrigation")
plt.ylabel("Yield (tons per hectare)")

plt.show()
