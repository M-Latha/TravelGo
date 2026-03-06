from flask import Flask, render_template, request, redirect, session
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = "travel_secret_key"

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["travelgo"]
bookings_collection = db["bookings"]


# ---------------- HOME ----------------
@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("home.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # simple login
        session["user"] = email

        return redirect("/")

    return render_template("login.html")


# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        session["user"] = email

        return redirect("/")

    return render_template("signup.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


# ---------------- SEARCH PACKAGES ----------------
@app.route("/search")
def search():

    if "user" not in session:
        return redirect("/login")

    return render_template("results.html")


# ---------------- BOOK PAGE ----------------
@app.route("/book/<place>")
def book(place):

    if "user" not in session:
        return redirect("/login")

    return render_template("booking.html", place=place)


# ---------------- CONFIRM BOOKING ----------------
@app.route("/confirm", methods=["POST"])
def confirm():

    if "user" not in session:
        return redirect("/login")

    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    date = request.form.get("date")
    people = request.form.get("people")
    place = request.form.get("place")

    booking_data = {
        "name": name,
        "email": email,
        "phone": phone,
        "date": date,
        "people": people,
        "place": place
    }

    bookings_collection.insert_one(booking_data)

    return render_template("confirmation.html", name=name, place=place)


# ---------------- VIEW BOOKINGS ----------------
@app.route("/bookings")
def view_bookings():

    if "user" not in session:
        return redirect("/login")

    all_bookings = bookings_collection.find()

    return render_template("bookings.html", bookings=all_bookings)


# ---------------- CLEAR BOOKINGS ----------------
@app.route("/clear_bookings")
def clear_bookings():

    bookings_collection.delete_many({})

    return redirect("/bookings")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)