import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/cac_2024.csv")

# Calculate average CAC
avg_cac = df["CAC"].mean()
print("Average CAC:", round(avg_cac, 2))  # Must be 230.64

# Industry target
industry_target = 150

# Visualization
plt.figure(figsize=(8, 5))
plt.plot(df["Quarter"], df["CAC"], marker="o", label="Company CAC")
plt.axhline(y=industry_target, color="r", linestyle="--", label="Industry Target (150)")
plt.title("Customer Acquisition Cost (2024)")
plt.ylabel("CAC ($)")
plt.xlabel("Quarter")
plt.legend()
plt.grid(True)
plt.savefig("data/cac_trend.png")
plt.show()
