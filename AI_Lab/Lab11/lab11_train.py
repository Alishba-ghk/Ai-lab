import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("diabetes_clean.csv")
X, y = df.drop(columns="target"), df["target"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)

print("Model: LinearRegression | train rows:", len(X_train), "| test rows:", len(X_test))
print("Feature order:", list(X.columns))
print(f"MAE : {mean_absolute_error(y_test, pred):.2f}")
print(f"RMSE: {mean_squared_error(y_test, pred) ** 0.5:.2f}")
print(f"R2  : {r2_score(y_test, pred):.3f}")
base = [y_train.mean()] * len(y_test)
print(f"Baseline (always predict training mean) MAE: {mean_absolute_error(y_test, base):.2f}")
worst = (y_test - pred).abs().idxmax()
print(f"Largest test error: row {worst}, actual {y_test[worst]}, predicted {pred[list(y_test.index).index(worst)]:.1f}")

joblib.dump(model, "model.pkl")
again = joblib.load("model.pkl").predict(X_test.head(3))
print("Reloaded model predictions:", again.round(1))
