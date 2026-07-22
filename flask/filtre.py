from flask import Flask, render_template, request
import pandas as pd 

app = Flask(__name__)

df = pd.read_csv("data_serier1_nett.csv")
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]


def render_image(url):
    if pd.isna(url):
        return ""
    return f'<img src="{url}" width="100">'


@app.route("/", methods=["GET", "POST"])
def csvtohtml():
    
    if request.method == "POST":
        action = request.form.get("action_type")
        
        if action == "random":
            filtered_df = df.sample(n=1)
            
        elif action == "filter":
            filtered_df = df.copy()
            selected_year = request.form.get("year")
            selected_genre = request.form.get("genre")
            selected_seasons = request.form.get("nbr_saison") 
            
            if selected_year:
                filtered_df = filtered_df[filtered_df['annee'].astype(str).str.contains(selected_year, na=False)]
            if selected_genre:
                filtered_df = filtered_df[filtered_df['genre'].astype(str).str.contains(selected_genre, na=False, case=False)]
            if selected_seasons:
                filtered_df = filtered_df[filtered_df['nbr_saison'].astype(str).str.contains(selected_seasons, na=False)]

    else:
        filtered_df = df.copy()

    html_table = filtered_df.to_html(
        index=False, 
        escape=False, 
        formatters={'cover_link': render_image} 
    )
    
    return render_template('projet.html', tables=[html_table])

if __name__ == '__main__':
    app.run(debug=True)