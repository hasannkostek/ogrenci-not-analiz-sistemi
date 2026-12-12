# Öğrenci Not Analiz Sistemi

`pandas` ve `matplotlib` kullanılarak geliştirilmiş, CSV tabanlı öğrenci verilerini okuyan, koşul bazlı filtreleyen ve not dağılımını sütun grafiği ile görselleştiren nesne yönelimli (OOP) Python uygulaması.

## Öne Çıkan Özellikler
- **Veri Okuma ve Hata Yönetimi:** `ogrenci_notlari.csv` dosyasından veri aktarma ve veri yüklenmeden yapılan işlemlerde istisna (`try-except` / `ValueError`) kontrolleri.
- **Koşullu Filtreleme (`pandas`):** Not eşiği (`80` üzeri), bölüm (`Yapay Zeka`) ve yaş kriterine (`22` üzeri) göre veri filtreleme.
- **Veri Görselleştirme (`matplotlib`):** Öğrenci notlarının sütun grafiği ile sunulması.

## Kullanılan Teknolojiler
- **Python**
- **pandas**
- **matplotlib**

## Kurulum ve Çalıştırma

```bash
git clone [https://github.com/hasannkostek/ogrenci-not-analiz-sistemi.git](https://github.com/hasannkostek/ogrenci-not-analiz-sistemi.git)
cd ogrenci-not-analiz-sistemi
pip install pandas matplotlib
python proje.py
```
Proje Yapısı:
ogrenci-not-analiz-sistemi/
├── ogrenci_notlari.csv
└── proje.py
