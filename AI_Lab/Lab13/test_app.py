import re
from app import app
client = app.test_client()
a = dict(Pclass="1", Sex="female", Embarked="C", Age="30", SibSp="0", Parch="0", Fare="80")
b = dict(Pclass="3", Sex="male", Embarked="S", Age="25", SibSp="0", Parch="0", Fare="8")
for name, data in [("valid 1", a), ("valid 2", b), ("invalid", {**a, "Age": ""})]:
    html = client.post("/", data=data).get_data(as_text=True)
    print(name, data, "->", re.findall(r"<h3>(.*?)</h3>", html)[0])
