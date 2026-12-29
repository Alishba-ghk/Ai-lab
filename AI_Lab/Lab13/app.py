import math
import joblib
import pandas as pd
from flask import Flask, render_template_string, request

app = Flask(__name__)
model = joblib.load("titanic_model.pkl")     # full pipeline: preprocessing + classifier
CHOICES = {"Pclass": ["1", "2", "3"], "Sex": ["male", "female"], "Embarked": ["S", "C", "Q"]}
NUMBERS = {"Age": (0, 100), "SibSp": (0, 10), "Parch": (0, 10), "Fare": (0, 600)}

PAGE = """<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Titanic Survival Estimate</title>
<style>body{font-family:sans-serif;max-width:420px;margin:24px auto;padding:0 12px}
label{display:block;margin-top:8px}input,select{width:100%;padding:6px}button{margin-top:12px;padding:8px 20px}</style>
<h2>Titanic Survival Estimate</h2><p>Historical data exercise, not a statement about any real person.</p>
<form method="post">
{% for name, options in choices.items() %}<label>{{ name }}</label><select name="{{ name }}">
{% for o in options %}<option {% if request.form.get(name) == o %}selected{% endif %}>{{ o }}</option>{% endfor %}</select>{% endfor %}
{% for name, r in numbers.items() %}<label>{{ name }} ({{ r[0] }} to {{ r[1] }})</label>
<input name="{{ name }}" value="{{ request.form.get(name, '') }}">{% endfor %}<button>Predict</button></form>
<h3>{{ message }}</h3>"""

def validate(form):
    row = {}
    for name, options in CHOICES.items():
        if form.get(name) not in options:
            raise ValueError(f"Choose a valid {name}")
        row[name] = int(form[name]) if name == "Pclass" else form[name]
    for name, (low, high) in NUMBERS.items():
        try:
            v = float(form.get(name, ""))
        except ValueError:
            raise ValueError(f"{name}: enter a number")
        if not math.isfinite(v) or not low <= v <= high:
            raise ValueError(f"{name}: must be {low} to {high}")
        row[name] = v
    return pd.DataFrame([row])

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        try:
            survived = model.predict(validate(request.form))[0]
            message = "Model estimate: " + ("Survived" if survived == 1 else "Did not survive")
        except ValueError as e:
            message = f"Error: {e}"
    return render_template_string(PAGE, choices=CHOICES, numbers=NUMBERS, message=message)

if __name__ == "__main__":
    app.run()
