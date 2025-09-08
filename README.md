# dict_reader

`csv.DictReader` ile `people.csv` dosyasını **başlıklara göre** okur ve her satırı sözlük (dict) olarak yazdırır.  
Bu mini örnek, CSV okuma temellerini ve `encoding/newline` ayarlarını pekiştirmek içindir.

## Dosyalar
- `people.csv` — örnek veri
- `dict_reader.py` — satırları DictReader ile okuyup ekrana yazdırır

## people.csv (örnek)
```csv
name,age,city
Ali,30,İzmir
Ayşe,27,Ankara
Mehmet,35,Muğla
Kod (özet)
python
Kodu kopyala
import csv

with open('people.csv', 'r', encoding='utf-8', newline='') as csvfile:
    dict_reader = csv.DictReader(csvfile)
    for row in dict_reader:
        print(row)
Çalıştırma
Depo kökünde:

bash
Kodu kopyala
python dict_reader.py
Beklenen çıktı (örnek)
text
Kodu kopyala
{'name': 'Ali', 'age': '30', 'city': 'İzmir'}
{'name': 'Ayşe', 'age': '27', 'city': 'Ankara'}
{'name': 'Mehmet', 'age': '35', 'city': 'Muğla'}
Notlar
encoding="utf-8" Türkçe karakterler içindir. Excel’den gelen bazı dosyalarda BOM varsa utf-8-sig kullanabilirsin.

Windows’ta boş satır problemi yaşamamak için newline="" önerilir.

DictReader alanlara kolon adlarıyla erişmeyi sağlar: row["name"], int(row["age"]), row["city"].
