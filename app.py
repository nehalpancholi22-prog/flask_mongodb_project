from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
uri = "mongodb+srv://nehalpancholi22_db_user:DWzWdYQEmCEQjgAQ@akki.vdie3rd.mongodb.net/?retryWrites=true&w=majority"
client = MongoClient(uri)

db = client["studentDB"]
collection = db["students"]

@app.route("/")
def home():
    return render_template("form.html")


@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form["name"]
        email = request.form["email"]

        collection.insert_one({
            "name": name,
            "email": email
        })

        return redirect(url_for("success"))

    except Exception as e:
        return render_template("form.html", error=str(e))


@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/students")
def students():
    all_students = collection.find()
    return render_template("students.html", students=all_students)


if __name__ == "__main__":
    app.run(debug=True)