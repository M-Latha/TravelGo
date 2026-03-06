from flask import Blueprint, render_template, request, redirect, session
from config import users_collection

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        users_collection.insert_one({
            "name": name,
            "email": email,
            "password": password
        })

        return redirect("/login")

    return render_template("signup.html")

@auth_routes.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = users_collection.find_one({
            "email": email,
            "password": password
        })

        if user:
            session["user"] = email
            return redirect("/dashboard")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")


@auth_routes.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@auth_routes.route("/logout")
def logout():
    session.pop("user",None)
    return redirect("/login")