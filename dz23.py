import psycopg2
conn = psycopg2.connect(
    dbname="postgres",       
    user="postgres",         
    password="qwerty192837",  
    host="localhost"
)
conn.autocommit = True
cur = conn.cursor()
cur.execute("CREATE DATABASE company db;")
print("База данных 'company db' создана.")
cur.execute("CREATE USER company user WITH PASSWORD '12345';")
print("Пользователь company user создан.")
cur.execute("GRANT ALL PRIVILEGES ON DATABASE company_db TO company_user;")
print("Пользователю выданы права на базу данных.")
cur.close()
conn.close()

conn = psycopg2.connect(
    dbname="company_db",
    user="company_user",
    password="12345",
    host="localhost"
)
cur = conn.cursor()
cur.execute("""
CREATE TABLE Salary (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100)
);
""")
conn.commit()
print("Таблица Salary успешно создана!")
cur.close()
conn.close()
