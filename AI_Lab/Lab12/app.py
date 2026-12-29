import math
import joblib
import pandas as pd
from flask import Flask, render_template_string, request

app = Flask(__name__)
model = joblib.load("model.pkl")      # loaded once, not retrained per request
# field: (label, minimum, maximum), in the same order as the training columns
FIELDS = {"age": ("Age", 19, 79), "bmi": ("Body mass index", 18, 43), "bp": ("Blood pressure", 62, 133),
          "s1": ("s1 total cholesterol", 97, 301), "s2": ("s2 LDL", 41, 243), "s3": ("s3 HDL", 22, 99),
          "s4": ("s4 cholesterol/HDL", 2, 10), "s5": ("s5 log triglycerides", 3.2, 6.2),
          "s6": ("s6 blood sugar", 58, 124), "sex_2": ("Sex code (0 = code 1, 1 = code 2)", 0, 1)}

PAGE = """<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Progression Estimator</title>
<style>body{font-family:sans-serif;max-width:460px;margin:24px auto;padding:0 12px}
label{display:block;margin-top:8px}input{width:100%;padding:6px}button{margin-top:12px;padding:8px 20px;background:#1f6f78;color:#fff;border:0}</style>
<h2>Diabetes Progression Estimator</h2><p>Student demo. Model estimate only, not medical advice.</p>
<form method="post">{% for name, f in fields.items() %}
<label>{{ f[0] }} ({{ f[1] }} to {{ f[2] }})</label><input name="{{ name }}" value="{{ request.form.get(name, '') }}">
{% endfor %}<button>Predict</button></form>
{% if error %}<p style="color:#b00020">{{ error }}</p>{% endif %}
{% if result is not none %}<h3>Estimated progression score: {{ result }}</h3>{% endif %}"""

def validate(form):
    values = {}
    for name, (label, low, high) in FIELDS.items():
        try:
            v = float(form.get(name, ""))
        except ValueError:
            raise ValueError(f"{label}: enter a number")
        if not math.isfinite(v) or not low <= v <= high:
            raise ValueError(f"{label}: must be between {low} and {high}")
        if name == "sex_2" and v not in (0, 1):
            raise ValueError(f"{label}: enter 0 or 1")
        values[name] = v
    return pd.DataFrame([values])

@app.route("/", methods=["GET", "POST"])
def home():
    result, error = None, None
    if request.method == "POST":
        try:
            result = round(float(model.predict(validate(request.form))[0]), 1)
        except ValueError as e:
            error = str(e)
    return render_template_string(PAGE, fields=FIELDS, result=result, error=error)

if __name__ == "__main__":
    app.run()
