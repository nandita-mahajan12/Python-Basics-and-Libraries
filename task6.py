from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/")
def home():
    return "Open /dashboard"

@app.route("/dashboard")
def dashboard():
 
    df = pd.read_csv("customers.csv")

    total_customers = len(df)

    #Plot: customers by country
    country_count = df["Country"].value_counts().head(5)

    plt.figure()
    country_count.plot(kind="bar")
    plt.title("Top 5 Countries")
    plt.savefig("static/chart.png")
    plt.close()

    return render_template(
        "dashboard.html",
        total_customers=total_customers
    )

if __name__ == "__main__":
    app.run(debug=True, port=5002)
