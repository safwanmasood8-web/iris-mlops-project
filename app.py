from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

# [IMPORTANT] Yahan apna wahi port daalo jo 'minikube service' ne diya tha
API_URL = "http://127.0.0.1:49682/invocations"

HTML_TEMPLATE = """
<html><body>
    <h2>Iris Model Prediction</h2>
    <form method="POST">
        Sepal L: <input name="sl" type="number" step="0.1"><br>
        Sepal W: <input name="sw" type="number" step="0.1"><br>
        Petal L: <input name="pl" type="number" step="0.1"><br>
        Petal W: <input name="pw" type="number" step="0.1"><br>
        <button type="submit">Predict</button>
    </form>
    {% if result %} <h3>Result: {{ result }}</h3> {% endif %}
</body></html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            data = [[float(request.form['sl']), float(request.form['sw']), float(request.form['pl']), float(request.form['pw'])]]
            payload = {"dataframe_split": {"columns": ["sepal length (cm)", "sepal width (cm)", "petal length (cm)", "petal width (cm)"], "data": data}}
            response = requests.post(API_URL, json=payload)
            result = response.json().get("predictions")
        except Exception as e:
            result = f"Error: {str(e)}"
    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(port=8000)