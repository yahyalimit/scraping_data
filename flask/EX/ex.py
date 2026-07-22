from flask import Flask, redirect ,url_for

app = Flask(__name__)

# @app.route("/")
# def home():
#     return "hello <h1>main page</h1>"

# @app.route("/<name>")
# def user(name):
#     oreturn f"Hellp {name}"

# @app.route("/admin")
# def admin():
#     return redirect(url_for("user", name="admin"))

# if __name__ == '__main__':
#     app.run( debug=True)

from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return "hello <h1>main page</h1>"

@app.route("/user/<name>")
def user(name):
    return f"Hello {name}!"

@app.route("/admin")
def admin():
    return redirect(url_for("user", name="admin"))

if __name__ == '__main__':
    app.run(debug=True)