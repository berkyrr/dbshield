# Saldiri: Kimlik dogrulama atlatma
Zafiyet: V2 | OWASP: A03 | CWE: CWE-89

Komut:
Invoke-RestMethod -Method Post "http://127.0.0.1:8000/login?username=admin''--&password=x"

Sonuc: "ok": true donuyor, parola kontrolu atlatiliyor.
Etki: Herhangi bir kullaniciya (admin dahil) parola bilmeden giris yapilabiliyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = 'http://127.0.0.1:8001/login?username=admin''--&password=x'
Invoke-RestMethod -Method Post -Uri $url

Sonuc: ok=False (kullanici bulunamadi, hata yok)
Durum: ENGELLENDI
Neden: Parametreli sorgu (?) kullanildigi icin admin''-- artik SQL yorum satiri
olarak degil, duz metin bir kullanici adi olarak araniyor ve eslesme bulunamiyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = 'http://127.0.0.1:8001/login?username=admin''--&password=x'
Invoke-RestMethod -Method Post -Uri $url

Sonuc: ok=False (kullanici bulunamadi, hata yok)
Durum: ENGELLENDI
Neden: Parametreli sorgu (?) kullanildigi icin admin''-- artik SQL yorum satiri
olarak degil, duz metin bir kullanici adi olarak araniyor ve eslesme bulunamiyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = 'http://127.0.0.1:8001/login?username=admin''--&password=x'
Invoke-RestMethod -Method Post -Uri $url

Sonuc: ok=False (kullanici bulunamadi, hata yok)
Durum: ENGELLENDI
Neden: Parametreli sorgu (?) kullanildigi icin admin''-- artik SQL yorum satiri
olarak degil, duz metin bir kullanici adi olarak araniyor ve eslesme bulunamiyor.
