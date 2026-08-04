from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql.expression import func # نستخدمها للاختيار العشوائي من قاعدة البيانات

app = Flask(__name__)

# الاتصال بقاعدة البيانات
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:2045@127.0.0.1/flask_app_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ربط الكود بجدول المسلسلات (الذي أسميناه users سابقاً)
class Series(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text)
    rating = db.Column(db.Float)
    image_link = db.Column('image link', db.Text)
    annee = db.Column(db.Text)
    genre = db.Column(db.Text)

# ---------------------------------------------------------
# المسارات الأساسية
# ---------------------------------------------------------
@app.route("/")
@app.route("/main")
def main():
    return render_template('base2.html', films=[])

# ---------------------------------------------------------
# مسار الأفلام (مؤقت حتى ننقل بيانات الأفلام لقاعدة البيانات)
# ---------------------------------------------------------
@app.route('/movies')
def movies():
    # نرسل قائمة فارغة مؤقتاً لتجنب أي أخطاء في صفحة movies.html
    return render_template('movies.html', films=[])
# ---------------------------------------------------------
# مسار الاختيار العشوائي (الجديد)
# ---------------------------------------------------------
@app.route("/index2")
def index2():
    # بدلاً من random.choice، نطلب من قاعدة البيانات جلب صف واحد عشوائياً
    random_series = Series.query.order_by(func.rand()).first()
    return render_template('index2.html', films=[random_series])

# ---------------------------------------------------------
# مسار الفلترة والبحث للمسلسلات (الجديد)
# ---------------------------------------------------------
@app.route('/series')
def series():
    selected_genre = request.args.get('genre', 'all')
    selected_rating = request.args.get('rating', 'all')
    
    # نبدأ استعلام قاعدة البيانات
    query = Series.query
    
    # 1. فلترة النوع (Genre)
    if selected_genre != 'all':
         # نطلب من قاعدة البيانات البحث عن الكلمة داخل عمود genre
        query = query.filter(Series.genre.ilike(f'%{selected_genre}%'))
        
    # 2. فلترة التقييم (Rating)
    if selected_rating != 'all':
        try:
            # نطلب من قاعدة البيانات جلب التقييمات الأكبر من أو تساوي الرقم
            query = query.filter(Series.rating >= float(selected_rating))
        except ValueError:
            pass
            
    # ننفذ البحث ونجلب النتائج المفلترة فقط!
    filtered_films = query.all()

    return render_template('series.html', films=filtered_films)

if __name__ == '__main__':
    app.run(debug=True)