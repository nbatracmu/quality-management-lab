from flask import Flask, request
from tickets import calculate_total

app = Flask(__name__)

@app.get("/total")
def total():
    quantity = int(request.args["quantity"])
    price = float(request.args["price"])
    return {"total": calculate_total(quantity, price)}

@app.get("/health")
def health():
    return {"status": "healthy"}
