import pandas as pd
from sqlalchemy import create_engine

# 1. Load your CSV file
# Replace 'your_data.csv' with the exact name of your CSV file
csv_file_path = '/home/yahya/Documents/py/projet scraping/resultat_csv/data_serier1_nett.csv' 
df = pd.read_csv(csv_file_path)

# 2. Set up your MySQL connection details
# Format: mysql+pymysql://username:password@localhost/database_name
db_user = 'root'            # Default MySQL user is usually 'root'
db_password = '2045'    # CHANGE THIS to your actual MySQL password
db_host = 'localhost'       
db_name = 'flask_app_db'

# Create the connection engine
engine = create_engine(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}")

# 3. Name your new table
table_name = 'users' # You can change this to whatever makes sense for your data

# 4. Transfer the data
print("Starting transfer...")
df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)
print(f"Success! Data from {csv_file_path} moved to the '{table_name}' table in MySQL.")