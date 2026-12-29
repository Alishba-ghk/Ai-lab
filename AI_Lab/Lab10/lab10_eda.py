import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("diabetes_raw.csv")      # raw file is never overwritten
print("Shape:", df.shape, "\nColumns:", list(df.columns))
df.info()
print(df.describe().round(2).T.to_string())
print("\nMissing values:\n", df.isnull().sum().to_string())
print("Duplicate rows:", df.duplicated().sum())
print("Sex codes:\n", df["sex"].value_counts().to_string())
print("\nCorrelation with target:\n", df.corr()["target"].round(3).sort_values(ascending=False).to_string())

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].hist(df["target"], bins=25, color="#1f6f78")
ax[0].set(title="Target distribution", xlabel="progression", ylabel="patients")
ax[1].scatter(df["bmi"], df["target"], s=12, color="#8e3b63")
ax[1].set(title="BMI vs target", xlabel="bmi", ylabel="progression")
plt.tight_layout()
plt.savefig("eda_plot.png", dpi=130)

clean = df.drop_duplicates()
clean = clean.fillna(clean.median())          # strategy: median (no effect if nothing is missing)
clean["sex"] = clean["sex"].astype(int)
clean = pd.get_dummies(clean, columns=["sex"], drop_first=True, dtype=int)   # sex_2: 1 if code is 2
print("\nRows before:", len(df), "after:", len(clean))
print("Processed columns:", list(clean.columns))
clean.to_csv("diabetes_clean.csv", index=False)
