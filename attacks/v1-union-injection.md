
## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = "http://127.0.0.1:8001/products?search=xyz'' UNION SELECT id, CONCAT(username,'':'',password_hash), 0 FROM dbo.users--"
Invoke-RestMethod -Uri $url

Sonuc: (buraya aldigin gercek ciktiyi yapistir - bos dizi veya hata bekleniyor)
Durum: (DOGRULANACAK)
Neden: Parametreli sorgu kullanildigi icin search degeri tek bir metin olarak
araniyor, UNION ifadesi SQL kodu olarak yorumlanmiyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = "http://127.0.0.1:8001/products?search=xyz'' UNION SELECT id, CONCAT(username,'':'',password_hash), 0 FROM dbo.users--"
Invoke-RestMethod -Uri $url

Sonuc: (buraya aldigin gercek ciktiyi yapistir - bos dizi veya hata bekleniyor)
Durum: (DOGRULANACAK)
Neden: Parametreli sorgu kullanildigi icin search degeri tek bir metin olarak
araniyor, UNION ifadesi SQL kodu olarak yorumlanmiyor.

## Sertlestirilmis surumde sonuc (port 8001)

Komut:
$url = "http://127.0.0.1:8001/products?search=xyz'' UNION SELECT id, CONCAT(username,'':'',password_hash), 0 FROM dbo.users--"
Invoke-RestMethod -Uri $url

Sonuc: (buraya aldigin gercek ciktiyi yapistir - bos dizi veya hata bekleniyor)
Durum: (DOGRULANACAK)
Neden: Parametreli sorgu kullanildigi icin search degeri tek bir metin olarak
araniyor, UNION ifadesi SQL kodu olarak yorumlanmiyor.

Guncelleme: Sertlestirilmis surumde sonuc DOGRULANDI - bos sonuc donuyor (Count=0),
UNION ifadesi SQL kodu olarak calismiyor, parametreli sorgu sayesinde duz metin olarak araniyor.
