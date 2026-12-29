import re
from app import app, FIELDS
client = app.test_client()
a = dict(zip(FIELDS, [59, 32.1, 101, 157, 93.2, 38, 4, 4.86, 87, 1]))
b = dict(zip(FIELDS, [48, 21.6, 87, 183, 103.2, 70, 3, 3.89, 69, 0]))
for name, data in [("valid 1", a), ("valid 2", b), ("invalid: text in age", {**a, "age": "abc"}),
                   ("invalid: missing bmi", {**a, "bmi": ""})]:
    html = client.post("/", data=data).get_data(as_text=True)
    msg = re.findall(r"<h3>(.*?)</h3>|<p style=\"color:#b00020\">(.*?)</p>", html)
    print(name, "| input:", data, "\n   ->", "".join(msg[0]))
