import hashlib
import pyodbc
from fastapi import FastAPI, HTTPException, Header

app = FastAPI(title='DBShield - HARDENED')

CONN = ('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=ShopLab;'
        'UID=app_login;PWD=LabOnly_Pass1!;Encrypt=yes;TrustServerCertificate=yes')


def db(user_id: int = 0):
    conn = pyodbc.connect(CONN)
    cur = conn.cursor()
    cur.execute("EXEC sp_set_session_context @key=N'user_id', @value=?", user_id)
    return conn, cur


def rows(cur):
    cols = [c[0] for c in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


@app.get('/products')
def products(search: str = ''):
    conn, cur = db()
    try:
        cur.execute('SELECT id, name, price FROM dbo.products WHERE name LIKE ?', f'%{search}%')
        return rows(cur)
    except Exception:
        raise HTTPException(status_code=500, detail=str(e))


@app.post('/login')
def login(username: str, password: str):
    pw = hashlib.md5(password.encode()).hexdigest()  # TODO: argon2 ile degistirilecek
    conn, cur = db()
    try:
        cur.execute('SELECT id, username, role FROM dbo.users WHERE username = ? AND password_hash = ?', username, pw)
        found = rows(cur)
        return {'ok': bool(found), 'user': found[0] if found else None}
    except Exception:
        raise HTTPException(status_code=500, detail=str(e))


@app.get('/orders/{order_id}')
def order(order_id: int, x_user_id: int = Header(...)):
    conn, cur = db(user_id=x_user_id)
    cur.execute('SELECT id, user_id, product_id, quantity, created_at FROM dbo.orders WHERE id = ?', order_id)
    result = rows(cur)
    if not result or result[0]['user_id'] != x_user_id:
        raise HTTPException(status_code=404, detail='Bulunamadi')
    return result


@app.get('/tickets')
def tickets(subject: str = ''):
    conn, cur = db()
    try:
        cur.execute('SELECT id FROM dbo.support_tickets WHERE subject LIKE ?', f'%{subject}%')
        return {'found': len(cur.fetchall()) > 0}
    except Exception:
        return {'found': False}
