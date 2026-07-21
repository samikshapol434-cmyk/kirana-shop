from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Product list
products = [
    {"id": 1, "name": "Rice", "price": 60, "stock": 50},
    {"id": 2, "name": "Wheat Flour", "price": 45, "stock": 40},
    {"id": 3, "name": "Sugar", "price": 50, "stock": 30},
    {"id": 4, "name": "Milk", "price": 30, "stock": 25},
    {"id": 5, "name": "Cooking Oil", "price": 120, "stock": 20},
    {"id": 6, "name": "Biscuits", "price": 20, "stock": 60},
    {"id": 7, "name": "Tea Powder", "price": 150, "stock": 15},
    {"id": 8, "name": "Soap", "price": 35, "stock": 35}
]

sales = []


@app.route("/")
def home():
    return render_template("index.html", products=products)


@app.route("/add_sale", methods=["POST"])
def add_sale():
    data = request.json

    customer = data.get("customer")
    cart = data.get("cart")
    total = data.get("total")

    sale = {
        "customer": customer,
        "cart": cart,
        "total": total
    }

    sales.append(sale)

    return jsonify({
        "success": True,
        "message": "Sale completed successfully!"
    })


@app.route("/sales")
def get_sales():
    return jsonify(sales)


if __name__ == "__main__":
    app.run(debug=True)
