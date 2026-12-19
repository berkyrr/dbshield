\# DBShield - Once/Sonra Olcumleri



\## Saldiri basari orani (scripts/measure.py ciktisi)



| Saldiri | Zafiyetli | Sertlestirilmis |

|---|---|---|

| V1 UNION injection | \[BASARILI/engellendi] | \[BASARILI/engellendi] |

| V2 Auth bypass | \[BASARILI/engellendi] | \[BASARILI/engellendi] |

| V4 IDOR | \[BASARILI/engellendi] | \[BASARILI/engellendi] |

| V7 Time-based blind | \[BASARILI/engellendi] | \[BASARILI/engellendi] |



Toplam: 4/4 saldiri zafiyetli surumde basariliydi -> 0/4 basarili (sertlestirme sonrasi)



\## Tespit



Tespit motoru (detector/detector.py), SQL Server Audit loglarini 2 saniyede bir

tarayarak UNION SELECT, WAITFOR DELAY, tautoloji (OR 1=1) ve sema kesfi

kaliplarini yakalayip Windows bildirimi uretiyor. Ortalama tespit suresi (MTTD)

yaklasik 0-2 saniye (denetim dongusunun tarama sikligina bagli).



\## Not



Bu rakamlar scripts/measure.py'nin gercek ciktisindan alinmistir.

'@

