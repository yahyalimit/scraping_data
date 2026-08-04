from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql.expression import func
from form import RegistrationForm, loginForm 

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:2045@127.0.0.1/flask_app_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Series(db.Model):
    __tablename__ = 'series'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text)
    rating = db.Column(db.Float)
    image_link = db.Column('image link', db.Text)
    annee = db.Column(db.Text)
    genre = db.Column(db.Text)

class Movie(db.Model):
    __tablename__ = 'movies'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text)
    image_link = db.Column('image link', db.Text)
    year = db.Column(db.Text)
    genre = db.Column(db.Text)
    time = db.Column(db.Text)
    overview = db.Column(db.Text)

@app.route("/")
@app.route("/main")
def main():
    return render_template('base2.html', films=[])

# random choce
@app.route("/index2")
def index2():

    random_series = Series.query.order_by(func.rand()).first()
    return render_template('index2.html', films=[random_series])

@app.route("/carte2")
def carte2():

    random_movie = Movie.query.order_by(func.rand()).first()
    return render_template('carte2.html', films=[random_movie])

# filtre series
@app.route('/series')
def series():
    selected_genre = request.args.get('genre', 'all')
    selected_rating = request.args.get('rating', 'all')
    search_query = request.args.get('search', '').strip()  
    
    query = Series.query
    
    if search_query:
        query = query.filter(Series.title.ilike(f'%{search_query}%'))
    
    if selected_genre != 'all':
        query = query.filter(Series.genre.ilike(f'%{selected_genre}%'))
        
    if selected_rating != 'all':
        try:
            query = query.filter(Series.rating >= float(selected_rating))
        except ValueError:
            pass
            
    filtered_films = query.all()
    return render_template('series.html', films=filtered_films, search_query=search_query)

#
# filtre movies 
#
@app.route('/movies')
def movies():
    selected_genre = request.args.get('genre', 'all')
    search_query = request.args.get('search', '').strip() 
    
    query = Movie.query

    if search_query:
        query = query.filter(Movie.title.ilike(f'%{search_query}%'))
    
    if selected_genre != 'all':
        query = query.filter(Movie.genre.ilike(f'%{selected_genre}%'))
        
    filtered_films = query.all()
    
    return render_template('movies.html', films=filtered_films)



if __name__ == '__main__':
    app.run(debug=True)