from flask import Flask, redirect, render_template 

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('login.html', title='About')


if __name__ == '__main__':
    app.run( debug=True)