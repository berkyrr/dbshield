# VULNERABLE BY DESIGN - yalnizca yerel lab icin. Gercek sistemlerde ASLA kullanma.
import hashlib
import pyodbc
from fastapi import FastAPI

app = FastAPI(title='DBShield - VULNERABLE BY DESIGN')

# V5: uygulama db_owner yetkili app_login ile baglaniyor
CONN = ('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=ShopLab;'
        'UID=app_login;PWD=LabOnly_Pass1!;Encrypt=yes;TrustServerCertificate=yes')


def db():
    return pyodbc.connect(CONN)


def rows(cur):
    cols = [c[0] for c in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


@app.get('/products')
def products(search: str = ''):
    # V1: string birlestirme (SQL injection), V3: hata mesaji disari donuyor
    sql = f"SELECT id, name, price FROM dbo.products WHERE name LIKE '%{search}%'"
    try:
        cur = db().cursor()
        cur.execute(sql)
        return rows(cur)
    except Exception as e:
        return {'error': str(e), 'sql': sql}


@app.post('/login')
def login(username: str, password: str):
    # V2: kullanici adinda string birlestirme (kimlik dogrulama atlatma), V6: MD5
    pw = hashlib.md5(password.encode()).hexdigest()
    sql = f"SELECT id, username, role FROM dbo.users WHERE username = '{username}' AND password_hash = '{pw}'"
    try:
        cur = db().cursor()
        cur.execute(sql)
        found = rows(cur)
        return {'ok': bool(found), 'user': found[0] if found else None}
    except Exception as e:
        return {'error': str(e), 'sql': sql}


@app.get('/orders/{order_id}')
def order(order_id: int):
    # V4: sahiplik kontrolu yok (IDOR)
    cur = db().cursor()
    cur.execute(f'SELECT id, user_id, product_id, quantity, created_at FROM dbo.orders WHERE id = {order_id}')
    return rows(cur)


@app.get('/users/{user_id}')
def user(user_id: int):
    # V4 + gereksiz veri: parola hash'i, maas, kart son 4 hane de donuyor
    cur = db().cursor()
    cur.execute(f'SELECT * FROM dbo.users WHERE id = {user_id}')
    return rows(cur)


@app.get('/tickets')
def tickets(subject: str = ''):
    # V7: sonuc gostermeyen ama sorguya enjekte edilebilen filtre (blind / zaman tabanli)
    sql = f"SELECT id FROM dbo.support_tickets WHERE subject LIKE '%{subject}%'"
    try:
        cur = db().cursor()
        cur.execute(sql)
        return {'found': len(cur.fetchall()) > 0}
    except Exception:
        return {'found': False}
