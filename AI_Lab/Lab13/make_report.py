"""Run after titanic_train.py and test_app.py: python make_report.py"""
import subprocess, sys
import pandas as pd
from report_style import build

def run(f):
    return subprocess.run([sys.executable, f], capture_output=True, text=True, check=True).stdout

train, tests = run("titanic_train.py"), run("test_app.py")
t = pd.read_csv("comparison.csv")
rows = [["Model", "Test accuracy"]] + [[m, f"{a:.4f}"] for m, a in t.values]
best = t.loc[t["Test accuracy"].idxmax()]
build("Lab13_Report.docx", 13, "Revision of Machine Learning: Titanic Survival Prediction", [
    ("Problem and features", ["Predict Survived (0/1) from Pclass, Sex, Age, SibSp, Parch, Fare and Embarked. "
        "PassengerId, Name, Ticket and Cabin are excluded. Source: https://www.kaggle.com/competitions/titanic/data "
        "(use is subject to the competition rules)."]),
    ("Preprocessing and settings", [["Numbers: median imputation and scaling.", "Categories: most frequent value and one-hot encoding.",
        "Split: test_size=0.2, random_state=42, stratify=y.", "Logistic Regression (max_iter=1000), Decision Tree (max_depth=4), Random Forest (200 trees), SVM (default RBF).",
        "Preprocessing sits inside the pipeline and is fitted on training rows only; fitting before the split would leak test information."]]),
    ("Model comparison", [("table", rows), f"Highest accuracy on this split: {best['Model']} ({best['Test accuracy']:.4f}). "
        "This is one split of a small historical dataset, so a small difference between models is not strong evidence."]),
    ("EDA and training output", [("code", train), ("image", "eda_plot.png")]),
    ("Application tests", ["The Flask app loads titanic_model.pkl, validates the form and calls predict().", ("code", tests)]),
    ("Edge case and limitations", ["A blank Age is rejected by the app, although the training pipeline can impute it. "
        "The confusion matrix above shows both error types. Accuracy hides which type is more frequent, and the data reflects 1912 social conditions."]),
    ("Reflection", ["I learned to keep preprocessing and model in one saved pipeline. Next time I would use cross-validation on the training data to choose the model."]),
    ("Responsible practice", ["Predictions are estimates from a historical dataset and are not certain outcomes about a real person."]),
])
print("Lab13_Report.docx created")
