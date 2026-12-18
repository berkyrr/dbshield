import hashlib
import random
import pyodbc
from faker import Faker

fake = Faker('tr_TR')
random.seed(42)
conn = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=ShopLab;Trusted_Connection=yes;TrustServerCertificate=yes')
cur = conn.cursor()
cur.fast_executemany = True

def md5(s):
    return hashlib.md5(s.encode()).hexdigest()

users = [
    ('admin', md5('admin123'), 'Lab Admin', 'admin@lab.local', '0000000000', '0000', 99999.00, 'admin'),
    ('alice', md5('password123'), 'Alice Lab', 'alice@lab.local', '1111111111', '1111', 50000.00, 'user'),
]
seen = {'admin', 'alice'}
while len(users) < 2000:
    u = fake.user_name()
    if u in seen:
        continue
    seen.add(u)
    users.append((u, md5(fake.password(length=8)), fake.name(), fake.email(), fake.phone_number()[:30],
                  str(random.randint(0, 9999)).zfill(4), round(random.uniform(20000, 120000), 2), 'user'))
cur.executemany('INSERT INTO dbo.users (username, password_hash, full_name, email, phone, card_last4, salary, role) VALUES (?,?,?,?,?,?,?,?)', users)

products = [(fake.word().capitalize() + ' ' + str(i), round(random.uniform(10, 2000), 2), random.randint(0, 500)) for i in range(1, 51)]
cur.executemany('INSERT INTO dbo.products (name, price, stock) VALUES (?,?,?)', products)

user_ids = [r[0] for r in cur.execute('SELECT id FROM dbo.users').fetchall()]
product_ids = [r[0] for r in cur.execute('SELECT id FROM dbo.products').fetchall()]
orders = [(random.choice(user_ids), random.choice(product_ids), random.randint(1, 5)) for _ in range(8000)]
cur.executemany('INSERT INTO dbo.orders (user_id, product_id, quantity) VALUES (?,?,?)', orders)

tickets = [(random.choice(user_ids), fake.sentence(nb_words=5), fake.paragraph()) for _ in range(500)]
cur.executemany('INSERT INTO dbo.support_tickets (user_id, subject, body) VALUES (?,?,?)', tickets)

conn.commit()
for t in ('users', 'products', 'orders', 'support_tickets'):
    print(t, cur.execute('SELECT COUNT(*) FROM dbo.' + t).fetchone()[0])
