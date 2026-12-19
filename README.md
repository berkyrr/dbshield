# \# DBShield

# 

# PostgreSQL yerine Microsoft SQL Server uzerinde, bilerek zafiyetli bir web

# uygulamasi kurup SQL injection ve yetki ihlali saldirilarini simule eden,

# ardindan sertlestirip SQL Server Audit tabanli gercek zamanli bir tespit

# sistemiyle bu saldirilari yakalayan bir siber guvenlik laboratuvari.

# 

# > \*\*Etik uyari:\*\* Buradaki tum saldirilar yalnizca bu repodaki izole, yerel

# > lab ortaminda calisir. Hicbir teknik baska bir sisteme uygulanmamalidir.

# 

# \## Mimari

# 

# ```

# app-vulnerable (8000)  ---\\

# &#x20;                           >---  SQL Server (ShopLab)  ---  SQL Server Audit  ---  detector.py  ---  Windows bildirimi

# app-hardened   (8001)  ---/

# ```

# 

# \## Hizli baslangic

# 

# 1\. SQL Server Developer + SSMS kurulu olmali (bkz. `docs/kurulum.md`)

# 2\. `.\\setup.ps1` ile veritabanini sifirdan kur

# 3\. `app-vulnerable` ve `app-hardened` klasorlerinden uvicorn'u baslat

# 4\. `python detector\\detector.py` ile tespit motorunu baslat

# 5\. `attacks\\` klasorundeki senaryolari dene

# 

# \## Bilerek birakilan zafiyetler

# 

# Tum liste: \[VULNERABILITIES.md](VULNERABILITIES.md)

# 

# | No | Zafiyet | OWASP |

# |---|---|---|

# | V1 | UNION tabanli SQL injection | A03 |

# | V2 | Kimlik dogrulama atlatma (SQL injection) | A03 |

# | V4 | IDOR (sahiplik kontrolu eksik) | A01 |

# | V5 | Asiri yetkili veritabani kullanicisi | A05 |

# | V6 | MD5 parola hash'i, duz metin hassas veri | A02 |

# | V7 | Zaman tabanli (blind) SQL injection | A03 |

# 

# \## Saldiri senaryolari

# 

# Her saldirinin adimlari, komutlari ve sonuclari `attacks/` klasorunde:

# \[v1-union-injection.md](attacks/v1-union-injection.md),

# \[v2-auth-bypass.md](attacks/v2-auth-bypass.md),

# \[v4-idor.md](attacks/v4-idor.md),

# \[v7-time-blind.md](attacks/v7-time-blind.md)

# 

# \## Sertlestirme

# 

# `app-hardened` surumunde: parametreli sorgular, en az yetki ilkesi (rol bazli

# erisim), Row-Level Security, oturum bazli sahiplik kontrolu.

# 

# \## Once/Sonra sonuclari

# 

# Tam tablo: \[docs/metrics.md](docs/metrics.md)

# 

# \## Tespit

# 

# `detector/detector.py`, SQL Server Audit loglarini tarayip supheli SQL

# kaliplarini (UNION SELECT, WAITFOR DELAY, tautoloji, sema kesfi) yakalar ve

# Windows bildirimi uretir.

# 

# \## Ogrendiklerim

# 

# \- SQL Server'da DENY, GRANT'tan her zaman daha guclu; bir kolonu tamamen

# &#x20; engellemek yerine hangi ucun gercekten neye ihtiyaci oldugunu ayirt etmek

# &#x20; gerekiyor.

# \- Parametreli sorgular ve Row-Level Security, uygulama kodu degismeden bile

# &#x20; guclu bir savunma katmani sagliyor.

# \- Denetim loglarini okumak, saldiriyi onlemekten farkli bir beceri: dogru

# &#x20; kaliplari yakalayip yanlis alarmlari elemek zaman aliyor.

# 

# \## Lisans

# 

# MIT

