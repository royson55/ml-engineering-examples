import os
from pathlib import Path

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv
from flask import Flask, jsonify, request

# Load DATABASE_URL from the .env file in the main folder
load_dotenv(Path(__file__).parent.parent / ".env")
DATABASE_URL = os.environ["DATABASE_URL"]

app = Flask(__name__)


def run_query(sql, params=None):
    """Run SQL and return the rows as a list of dictionaries."""
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall() if cur.description else []


@app.get("/")
def home():
    return jsonify({
        "message": "Shop API is running",
        "endpoints": ["/products", "/products/<id>", "/stats/revenue-by-category"],
    })


# GET /products  or  GET /products?category=Tops
@app.get("/products")
def list_products():
    category = request.args.get("category")
    if category:
        rows = run_query(
            "SELECT product_id, name, category, price::float AS price "
            "FROM products WHERE category = %s ORDER BY product_id",
            (category,),
        )
    else:
        rows = run_query(
            "SELECT product_id, name, category, price::float AS price "
            "FROM products ORDER BY product_id"
        )
    return jsonify(rows)


# GET /products/3
@app.get("/products/<int:product_id>")
def get_product(product_id):
    rows = run_query(
        "SELECT product_id, name, category, price::float AS price "
        "FROM products WHERE product_id = %s",
        (product_id,),
    )
    if not rows:
        return jsonify({"error": f"No product with id {product_id}"}), 404
    return jsonify(rows[0])


# POST /products  with JSON: {"name": "...", "category": "...", "price": 1299}
@app.post("/products")
def create_product():
    data = request.get_json(silent=True) or {}
    missing = [f for f in ("name", "category", "price") if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400
    try:
        price = float(data["price"])
    except (TypeError, ValueError):
        return jsonify({"error": "price must be a number"}), 400
    if price <= 0:
        return jsonify({"error": "price must be above 0"}), 400

    rows = run_query(
        "INSERT INTO products (name, category, price) VALUES (%s, %s, %s) "
        "RETURNING product_id, name, category, price::float AS price",
        (data["name"], data["category"], price),
    )
    return jsonify(rows[0]), 201


# GET /stats/revenue-by-category  (your SQL Query 5, served as an API)
@app.get("/stats/revenue-by-category")
def revenue_by_category():
    rows = run_query(
        "SELECT p.category, SUM(oi.quantity * p.price)::float AS revenue "
        "FROM order_items oi JOIN products p ON p.product_id = oi.product_id "
        "GROUP BY p.category ORDER BY revenue DESC"
    )
    return jsonify(rows)


if __name__ == "__main__":
    app.run(debug=True)