import pandas as pd
from sqlalchemy import create_engine, text

# 1. الاتصال بقاعدة البيانات (لا تنسَ تغيير 123456 إلى كلمة المرور الخاصة بك)
engine = create_engine('mysql+pymysql://root:2045@127.0.0.1/flask_app_db')

print("read file csv")
# 2. مسار ملف الأفلام الخاص بك
df = pd.read_csv('projet scraping/resultat_csv/movies1.csv')

print("we working")
# 3. إرسال البيانات إلى قاعدة البيانات
# ستقوم هذه الدالة بإنشاء الجدول تلقائياً ووضع البيانات فيه
df.to_sql('movies', con=engine, if_exists='replace', index=False)

# 4. إضافة عمود ID ليكون المفتاح الأساسي (Primary Key)
with engine.connect() as conn:
    conn.execute(text("ALTER TABLE movies ADD COLUMN id INT AUTO_INCREMENT PRIMARY KEY FIRST;"))
    conn.commit()

print("good import")