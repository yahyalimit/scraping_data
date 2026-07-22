from flask import Flask, redirect, url_for, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", content ="Testing")

@app.route("/login",methods=["post","get"])
def login():
    return render_template("login.html")

@app.route("/usr/<usr>")
def user(usr):
    return f"<h1>{usr}</h1>"

if __name__ == "__main__":
    app.run(debug=True)
