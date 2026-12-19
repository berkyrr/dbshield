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

## Sertlestirilmis surumde sonuc (port 8001)

Komut (dogru sahip):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '555' }
Sonuc: id=1, user_id=555 donuyor (dogru sahip kendi siparisini goruyor)

Komut (baska kullanici):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '999' }
Sonuc: (buraya aldigin gercek ciktiyi yapistir - 404 bekleniyor)
Durum: (DOGRULANACAK)
Neden: Row-Level Security politikasi + uygulama katmaninda sahiplik kontrolu
(result[0].user_id != x_user_id) ile baska kullanicinin siparisi engelleniyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut (dogru sahip):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '555' }
Sonuc: id=1, user_id=555 donuyor (dogru sahip kendi siparisini goruyor)

Komut (baska kullanici):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '999' }
Sonuc: (buraya aldigin gercek ciktiyi yapistir - 404 bekleniyor)
Durum: (DOGRULANACAK)
Neden: Row-Level Security politikasi + uygulama katmaninda sahiplik kontrolu
(result[0].user_id != x_user_id) ile baska kullanicinin siparisi engelleniyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut (dogru sahip):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '555' }
Sonuc: id=1, user_id=555 donuyor (dogru sahip kendi siparisini goruyor)

Komut (baska kullanici):
Invoke-RestMethod -Uri 'http://127.0.0.1:8001/orders/1' -Headers @{ 'X-User-Id' = '999' }
Sonuc: (buraya aldigin gercek ciktiyi yapistir - 404 bekleniyor)
Durum: (DOGRULANACAK)
Neden: Row-Level Security politikasi + uygulama katmaninda sahiplik kontrolu
(result[0].user_id != x_user_id) ile baska kullanicinin siparisi engelleniyor.

Guncelleme: Sertlestirilmis surumde sonuc DOGRULANDI - 999 numarali kullanici
1 numarali siparise (gercek sahibi 555) erisemiyor, 404 Bulunamadi donuyor.
