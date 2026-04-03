from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64

app = Flask(__name__)

# Load model
model = pickle.load(open("glass_model.pkl", "rb"))

# Load dataset
df = pd.read_csv("glass.csv")

# Glass types
glass_types = {
    1: "Building Windows Float Glass",
    2: "Vehicle Window Glass",
    3: "Building Windows Non-Float Glass",
    5: "Containers",
    6: "Tableware",
    7: "Headlamps"
}

# 🔹 Bar Graph
def generate_graph(values):
    labels = ["RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe"]

    plt.figure(figsize=(5,3))
    plt.bar(labels, values, color="#6366f1")
    plt.title("Glass Composition")
    plt.grid(True, linestyle='--', alpha=0.6)

    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plt.close()

    return base64.b64encode(img.getvalue()).decode()

# 🔹 Heatmap
def generate_heatmap():
    plt.figure(figsize=(5,3))
    sns.heatmap(
        df.select_dtypes(include=[np.number]).corr(),
        cmap="coolwarm",
        linewidths=1,
        linecolor='black'
    )

    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plt.close()

    return base64.b64encode(img.getvalue()).decode()

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    graph = None
    heatmap = None

    if request.method == "POST":
        try:
            values = [
                float(request.form["RI"]),
                float(request.form["Na"]),
                float(request.form["Mg"]),
                float(request.form["Al"]),
                float(request.form["Si"]),
                float(request.form["K"]),
                float(request.form["Ca"]),
                float(request.form["Ba"]),
                float(request.form["Fe"])
            ]

            pred = model.predict([values])[0]
            glass_name = glass_types.get(pred, "Unknown")

            prediction = f"Type No: {pred} - {glass_name}"

            graph = generate_graph(values)
            heatmap = generate_heatmap()

        except:
            prediction = "⚠️ Invalid Input! Please enter valid numbers."

    return render_template(
        "index.html",
        prediction=prediction,
        graph=graph,
        heatmap=heatmap
    )

if __name__ == "__main__":
    app.run(debug=True)