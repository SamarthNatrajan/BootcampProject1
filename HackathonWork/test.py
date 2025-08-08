# create_tables.py
from db_config import get_connection

# Get the connection
conn = get_connection()
cursor = conn.cursor()

cursor = conn.cursor()
cursor.execute("select * from category")  
rows = cursor.fetchall()  # Fetch all results into a list of tuples

for row in rows:
    print(row)



cursor.close()
conn.close()
