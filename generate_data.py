from faker import Faker
import psycopg2
import random

conn = psycopg2.connect(
    dbname="tourism_db",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)

cur = conn.cursor()
fake = Faker()

#RESORTS5
for _ in range(5):
    cur.execute("""
        INSERT INTO resorts(resort_name, region, altitude)
        VALUES (%s, %s, %s)
    """, (
        fake.city(),
        fake.country(),
        random.randint(1000, 4000)
    ))

cur.execute("SELECT resort_id FROM resorts")
resort_ids = [row[0] for row in cur.fetchall()]

#ATTRACTIONS20
for _ in range(20):
    cur.execute("""
        INSERT INTO attractions(resort_id, attraction_name, type)
        VALUES (%s, %s, %s)
    """, (
        random.choice(resort_ids),
        fake.word(),
        random.choice(["Lake", "Mountain", "Cable", "View"])
    ))

#CABLE CARS10git
for _ in range(10):
    cur.execute("""
        INSERT INTO cable_cars(resort_id, cable_name, capacity_per_hour)
        VALUES (%s, %s, %s)
    """, (
        random.choice(resort_ids),
        fake.word(),
        random.randint(100, 1000)
    ))

#VISITORS100
for _ in range(100):
    cur.execute("""
        INSERT INTO visitors(full_name, country, age)
        VALUES (%s, %s, %s)
    """, (
        fake.name(),
        fake.country(),
        random.randint(18, 70)
    ))

#SAFE IDS

cur.execute("SELECT visitor_id FROM visitors")
visitor_ids = [row[0] for row in cur.fetchall()]

cur.execute("SELECT attraction_id FROM attractions")
attraction_ids = [row[0] for row in cur.fetchall()]

cur.execute("SELECT cable_id FROM cable_cars")
cable_ids = [row[0] for row in cur.fetchall()]

#VISITS1000
for _ in range(1000):
    cur.execute("""
        INSERT INTO visits(
            visitor_id,
            attraction_id,
            cable_id,
            visit_date,
            tickets_count,
            amount_paid,
            status
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s)
    """, (
        random.choice(visitor_ids),
        random.choice(attraction_ids),
        random.choice(cable_ids),
        fake.date_between('-2y', 'today'),
        random.randint(1, 6),
        random.randint(3000, 60000),
        random.choice(["Completed", "Cancelled", "Pending"])
    ))

#SAVE
conn.commit()
cur.close()
conn.close()

print("1000 жазба сәтті жасалды!")