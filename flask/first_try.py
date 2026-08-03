from flask import Flask, redirect, render_template,url_for, request
import csv
import pandas as pd
import random

# import data

with open("projet scraping/resultat_csv/data_serier1_nett.csv",mode="r",encoding="utf-8") as file:
    get_series = list(csv.DictReader(file)) 


with open("projet scraping/resultat_csv/movies1.csv",mode="r",encoding="utf-8") as file:
    get_movies = list(csv.DictReader(file))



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
    films = get_series
    
    random_movie = random.choice(films)
    

    return render_template('index2.html',films=[random_movie])


@app.route("/carte2")
def carte2():
    films = get_movies
    
    random_movie = random.choice(films)
    

    return render_template('carte2.html',films=[random_movie])




@app.route('/movies')
def movies():
    all_films = get_movies
    
    selected_genre = request.args.get('genre', 'all')
    selected_rating = request.args.get('rating', 'all')
    selected_year = request.args.get('year', 'all')
    
    filtered_films = []
    
    for film in all_films:
        match_genre = (selected_genre == 'all') or (selected_genre.lower() in film.get('genre', '').lower())
        
        # rating
        match_rating = True
        if selected_rating != 'all':
            try:
                match_rating = float(film.get('rating', 0)) >= float(selected_rating)
            except ValueError:
                match_rating = False
        
        
        match_year = True
        if selected_year != 'all':
            try:
                year_str = str(film.get('year', '')).strip()[-4:]

                year = int(year_str) if year_str.isdigit() else 0
                
                if selected_year == '2020' and year < 2020:
                    match_year = False
                elif selected_year == '2010' and (year < 2010 or year >= 2020):
                    match_year = False
                elif selected_year == '2000' and (year < 2000 or year >= 2010):
                    match_year = False
                elif selected_year == '1900' and (year < 1900 or year >= 2000):
                     match_year = False
            except Exception:
                match_year = False
        
        if match_genre and match_rating and match_year:
            filtered_films.append(film)

    return render_template('movies.html', films=filtered_films)



@app.route('/series')
def series():
    all_films = get_series
    
    selected_genre = request.args.get('genre', 'all')
    selected_rating = request.args.get('rating', 'all')
    selected_year = request.args.get('year', 'all')
    
    filtered_films = []
    
    for film in all_films:
        #  Genre 
        match_genre = (selected_genre == 'all') or (selected_genre.lower() in film.get('genre', '').lower())
        
        #  Rating
        match_rating = True
        if selected_rating != 'all':
            try:
                match_rating = float(film.get('rating', 0)) >= float(selected_rating)
            except ValueError:
                match_rating = False
        
        match_year = True
        if selected_year != 'all':
            try:

                year_str = str(film.get('annee', '')).strip()[:4]

                year = int(year_str) if year_str.isdigit() else 0
                
                if selected_year == '2020' and year < 2020:
                    match_year = False
                elif selected_year == '2010' and (year < 2010 or year >= 2020):
                    match_year = False
                elif selected_year == '2000' and (year < 2000 or year >= 2010):
                    match_year = False
                elif selected_year == '1900' and (year < 1900 or year >= 2000):
                     match_year = False
            except Exception:
                match_year = False
        
        if match_genre and match_rating and match_year:
            filtered_films.append(film)

    return render_template('series.html', films=filtered_films)

if __name__ == '__main__':
    app.run( debug=True)