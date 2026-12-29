"""Put Kaggle's Titanic train.csv in this folder, then run: python titanic_train.py"""
import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("train.csv")
print("HEAD\n", df.head().to_string(), "\nTAIL\n", df.tail().to_string())
print("Shape:", df.shape, "\nColumns:", list(df.columns), "\nTypes:\n", df.dtypes.to_string())
print("Missing:\n", df.isnull().sum().to_string(), "\nDuplicates:", df.duplicated().sum())
print("Target distribution:\n", df["Survived"].value_counts().to_string())
for col in ["Sex", "Pclass"]:
    print(f"Survival rate by {col}:\n", df.groupby(col)["Survived"].mean().round(3).to_string())
df.groupby(["Pclass", "Sex"])["Survived"].mean().unstack().plot.bar(title="Survival rate")
plt.tight_layout()
plt.savefig("eda_plot.png", dpi=130)

num = ["Age", "SibSp", "Parch", "Fare"]
cat = ["Pclass", "Sex", "Embarked"]
X, y = df[num + cat], df["Survived"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

prep = ColumnTransformer([
    ("num", Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num),
    ("cat", Pipeline([("fill", SimpleImputer(strategy="most_frequent")),
                      ("encode", OneHotEncoder(handle_unknown="ignore"))]), cat)])
models = {"Logistic Regression": LogisticRegression(max_iter=1000),
          "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
          "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
          "SVM": SVC()}

results, fitted = [], {}
for name, model in models.items():
    fitted[name] = Pipeline([("prep", clone(prep)), ("model", model)]).fit(X_train, y_train)
    results.append((name, accuracy_score(y_test, fitted[name].predict(X_test))))

table = pd.DataFrame(results, columns=["Model", "Test accuracy"])
print("\n", table.to_string(index=False))
table.to_csv("comparison.csv", index=False)
best = table.loc[table["Test accuracy"].idxmax(), "Model"]
print("Best on this test split:", best)
print("Confusion matrix [rows=actual, cols=predicted]:\n", confusion_matrix(y_test, fitted[best].predict(X_test)))
joblib.dump(fitted[best], "titanic_model.pkl")
