import pandas as pd
import psycopg2
import matplotlib.pyplot as plt

conn = psycopg2.connect(
    dbname="tourism_db",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)

df = pd.read_sql("SELECT * FROM visits", conn)

df = df.dropna()
df['visit_date'] = pd.to_datetime(df['visit_date'])

#Line chart

monthly = df.groupby(df['visit_date'].dt.month)['amount_paid'].sum()

monthly_rolling = monthly.rolling(window=2).mean()

monthly_pct = monthly.pct_change() * 100

pivot = pd.pivot_table(
    df,
    values='amount_paid',
    index=df['visit_date'].dt.month,
    aggfunc='sum'
)

plt.figure()
monthly.plot(kind='line')
plt.title("Айлар бойынша табыс динамикасы")
plt.show()

#Pie chart
plt.figure()
df['status'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Статус үлесі")
plt.show()

#Bar chart
plt.figure()
df['status'].value_counts().plot(kind='bar')
plt.title("Тапсырыс статусы бойынша салыстыру")
plt.xlabel("Status")
plt.ylabel("Count")
plt.show()

#Scatter plot
plt.figure()
plt.scatter(df['tickets_count'], df['amount_paid'])
plt.title("Билет саны мен төлем арасындағы байланыс")
plt.xlabel("Tickets Count")
plt.ylabel("Amount Paid")
plt.show()

#Histogram
plt.figure()
plt.hist(df['amount_paid'], bins=20)
plt.title("Төлем сомаларының таралуы")
plt.xlabel("Amount Paid")
plt.ylabel("Frequency")
plt.show()
