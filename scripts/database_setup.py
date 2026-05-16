import sqlite3
import pandas as pd

conn = sqlite3.connect('database/greenhell.db')

df = pd.read_csv('data/cleaned/final_dataset.csv')

df.to_sql('race_results', conn, if_exists='replace', index=False)

print('Database created successfully')

conn.close()