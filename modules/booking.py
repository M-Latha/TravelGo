from flask import Blueprint, render_template, request, session
from config import bookings_collection

booking_routes = Blueprint("booking", __name__)

@booking_routes.route("/book", methods=["POST"])
def book():

    item = request.form["item"]
    price = request.form["price"]

    booking = {
        "user": session.get("user"),
        "item": item,
        "price": price
    }

    bookings_collection.insert_one(booking)

    return render_template("success.html", item=item)