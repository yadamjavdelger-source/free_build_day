from flask import Flask, render_template, url_for
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

app = Flask(__name__, static_folder="static")
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR.parent / "exam_scores.csv"
PLOT_FILE = BASE_DIR / "static" / "scores.png"
PLOT_FILE.parent.mkdir(exist_ok=True, parents=True)

df = pd.read_csv(DATA_FILE)
plt.figure(figsize=(10, 5))
plt.plot(df["Names"], df["Mid-Term_score"], marker="o")
plt.xlabel("Student Names")
plt.ylabel("Student Scores")
plt.title("Student Mid-Term exam scores")
plt.tight_layout()
plt.savefig(PLOT_FILE)
plt.close()

@app.route("/")
def home_page():
    return render_template("home_page.html")
@app.route("/scores")
@app.route("/scores/<name>")
def scores(name=None):
    return render_template(
        "scores.html",
        image_url=url_for("static", filename="scores.png"),
        name=name,
    )
@app.route("/four")
def four():
    return render_template(
        "cover1.html", image_url=url_for("static", filename="cover1.jpg")
    )





if __name__ == "__main__":
    app.run(debug=True)