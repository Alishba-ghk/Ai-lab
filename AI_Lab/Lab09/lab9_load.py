from sklearn.datasets import load_diabetes

# Public diabetes dataset (442 patients, anonymous) bundled with scikit-learn
df = load_diabetes(as_frame=True, scaled=False).frame
df.to_csv("diabetes_raw.csv", index=False)

print("HEAD:\n", df.head().to_string())
print("\nTAIL:\n", df.tail().to_string())
print("\nShape:", df.shape)
print("Columns:", list(df.columns))
print("Target: target (disease progression after one year, numeric -> regression)")
print("Features:", list(df.columns.drop("target")))
