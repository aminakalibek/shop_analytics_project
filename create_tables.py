import psycopg2

conn = psycopg2.connect(
    dbname="tourism_db",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS resorts (
    resort_id SERIAL PRIMARY KEY,
    resort_name VARCHAR(100),
    region VARCHAR(100),
    altitude INT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS cable_cars (
    cable_id SERIAL PRIMARY KEY,
    resort_id INT REFERENCES resorts(resort_id),
    cable_name VARCHAR(100),
    capacity_per_hour INT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS attractions (
    attraction_id SERIAL PRIMARY KEY,
    resort_id INT REFERENCES resorts(resort_id),
    attraction_name VARCHAR(100),
    type VARCHAR(50)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS visitors (
    visitor_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100),
    country VARCHAR(100),
    age INT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS visits (
    visit_id SERIAL PRIMARY KEY,
    visitor_id INT REFERENCES visitors(visitor_id),
    attraction_id INT REFERENCES attractions(attraction_id),
    cable_id INT REFERENCES cable_cars(cable_id),
    visit_date DATE,
    tickets_count INT,
    amount_paid NUMERIC,
    status VARCHAR(20)
);
""")

conn.commit()


cur.close()
conn.close()