from flask import Flask, render_template, url_for,flash,redirect
from form import RegistrationForm, loginForm

app = Flask(__name__)

app.config['SECRET_KEY']= 'c3079fd5ebdb878efddbb3911ba484d5d85b3734186297703f0f4ce583e5952d'

posts =[
    {
        'author':'yahya',
        'titlee':'tiiiiitle',
        'content':'first post',
        'date': '2005/05'
    },
    {
        'author':'xyahya',
        'titlee':'tiiiiitle',
        'content':'first post',
        'date': '2005/05'
    }
]

@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html',posts=posts)

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/register", methods=['Get','Post'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f'Account created for{form.username.data}!','success')
        return redirect(url_for('home'))
    return render_template('register.html', title ='Register', form=form)

@app.route("/login")
def login():
    form = loginForm()
    return render_template('login.html', title ='login' , form=form)


if __name__ == '__main__':
    app.run( debug=True)