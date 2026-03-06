from flask import Blueprint, render_template, request

search_routes = Blueprint("search", __name__)

@search_routes.route("/search", methods=["GET", "POST"])
def search():

    travels = []

    if request.method == "POST":

        travel_type = request.form.get("type")

        if travel_type == "bus":
            travels = [
                {"place": "KSRTC Bus", "price": 500},
                {"place": "VRL Bus", "price": 650},
                {"place": "SRS Bus", "price": 700}
            ]

        elif travel_type == "hotel":
            travels = [
                {"place": "Taj Hotel", "price": 3500},
                {"place": "Marriott Hotel", "price": 4200},
                {"place": "ITC Hotel", "price": 3900}
            ]

        elif travel_type == "flight":
            travels = [
                {"place": "IndiGo Flight", "price": 5500},
                {"place": "Air India Flight", "price": 6200},
                {"place": "SpiceJet Flight", "price": 5800}
            ]

    return render_template("results.html", travels=travels)