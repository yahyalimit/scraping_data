from flask import Flask, redirect, render_template,url_for
import csv
import pandas as pd
import random


def get_series():
    with open("projet scraping/resultat_csv/data_serier1_nett.csv",mode="r",encoding="utf-8") as file:
        return list(csv.DictReader(file)) 

def get_movies():
    with open("projet scraping/resultat_csv/movies1.csv",mode="r",encoding="utf-8") as file:
        return list(csv.DictReader(file))

app = Flask(__name__)

@app.route("/")
@app.route("/main")
def main():
    return render_template('base2.html', films=[])



@app.route("/base2")
def base():
    return render_template('base2.html', films=[])



@app.route("/index2")
def index2():
    films = get_series()
    
    random_movie = random.choice(films)
    

    return render_template('index2.html',films=[random_movie])


@app.route("/carte2")
def carte2():
    films = get_movies()
    
    random_movie = random.choice(films)
    

    return render_template('carte2.html',films=[random_movie])




@app.route('/movies')
def movies():
    films = get_movies()
    # This renders the new movies.html file
    return render_template('movies.html',films=films)


@app.route('/series')
def series():
    films = get_series()
    # This renders the new series.html file
    return render_template('series.html',films=films)


if __name__ == '__main__':
    app.run( debug=True)