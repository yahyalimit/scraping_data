from flask import Flask, render_template
import pandas as pd 

app = Flask(__name__)

df = pd.read_csv("data_serier1_nett.csv")

@app.route("/")
def csvtohtml():
    html_table = df.to_html()
    
    return render_template('index1.html', tables=[html_table],index = None)

if __name__ == '__main__':
    app.run(debug=True)