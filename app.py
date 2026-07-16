from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    products = [
        {"n": "Milk", "p": 35, "e": "15-07-2026"},
        {"n": "Rice", "p": 60, "e": "30-12-2026"},
        {"n": "Tea", "p": 220, "e": "10-01-2027"},
        {"n": "Sugar", "p": 45, "e": "20-11-2026"},
        {"n": "Oil", "p": 150, "e": "05-09-2026"},
        {"n": "Soap", "p": 38, "e": "01-03-2028"}
    ]

    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)