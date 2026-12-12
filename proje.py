"""
Öğrenci Not Analiz Projesi

Plan:
    1- csv dosyasından öğrenci verilerini oku
    2- temel istatistiksel hesaplamalar (numpy)
    3- filtreeme (pandas)
    4- öğrenci notlarını görselleştirme (matplotlib)
    5- oop ile yapıyı class üzerinde toplama
    6- hata yönetimi 

Veri Seti:
    - isim, yaş, bölüm, not

Kurulumlar: 
    - pip install numpy pandas matplotlib
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class OgrenciNotanalizSistemi:
    """
        Öğrenci not verilerini okuyan, analiz eden, filtreleyen ve görselleştiren bir sınıf olacak !!!
        Attributeler: 
            dosya_yolu (str): okunacak csv dosyasının yolu
            df (pd.dataFrame): okunan veri seti
    """
    def __init__(self, dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.df = None

    def veri_oku(self):
        """
            csv dosyasını okur ve df içerisine yükler !
        """
        try:                 # hata yönetimi
            self.df = pd.read_csv(self.dosya_yolu)

            if(self.df.empty):  
                raise ValueError("csv dosyası boş")       # hata mesajı !

            # değilse gerekli sütunları tanımla
            gerekli_sutunlar = {"isim", "yas", "bolum", "not"}

            # dosyada gerekli sütunlar var mı kontrolü !
            if not gerekli_sutunlar.issubset(self.df.columns):
                raise ValueError(f"csv dosyasında gerekli sütunlar eksik"
                                 f"gerekli sütunda olması gerekenler: {gerekli_sutunlar}")

            self.df["not"] = pd.to_numeric(self.df["not"], errors="raise")  # notları str'ye dönüştürdük + hata varsa verecek !
            print("Veri başarıyla okundu")
            print(self.df)

        except FileNotFoundError:
            print(f"hata: {self.dosya_yolu} bulunamadı")
        except pd.errors.EmptyDataError:
            print("csv dosyası boş")
        except ValueError as e:
            print(f"hata: {e}")
        except Exception as e:
            print(f"Beklenmeyen hata: {e}")

    def numpy_ile_hesaplama(self):
        """
        hseaplanan değerler: ort, max_not, min_not, standart_sapma
        """
        try:
            if self.df is None:         # önce  veri yüklenmiş olmalı
                raise ValueError("Önce veri yüklenmeli !")

            # not sütununu numpy verisine çevir
            notlar = self.df["not"].to_numpy() 

            # numpy ile temel istatistikleri hesaplama 
            print(f"Ortalama: {np.men(notlar)}")
            print(f"En yüksek not: {np.max(notlar)}")
            print(f"En düşük not: {np.min(notlar)}")
            print(f"Standart Sapma: {np.std(notlar)}")

        except ValueError as hata:
            print(f"Hata: {hata}")
        except Exception as e:
            print(f"Beklenmeyen bir hata oluştu: {e}")

    def pandas_ile_filtreleme(self):
        """
        Filtrelemeler: 
            - notu 80'den büyük olan öğrenciler
            - bölümü yapay zeka olanlar
            - yaşı 22'den büyük olanlar
        """
        try:
            if self.df is None:
                raise ValueError("Önce veri okunmalıdır !")

            print("Pandas ile Filtreleme Sonuçları:")
            # notu 80'den büyükler
            yuksek_notlular = self.df[self.df["not"] > 80]
            print(f"Notu 80'den Büyük Öğrenciler: \n{yuksek_notlular}")

            # bölümü yapay zeka olanlar
            yz = self.df[self.df["bolum"] == "Yapay Zeka"]
            print(f"Bölümü Yapay Zeka Olan Öğrenciler: \n{yz}")

            # yaşı 22'den büyükler
            yi = self.df[self.df["yas"] > 22]
            print(f"Yaşı 22'den Büyük Olan Öğrenciler: \n{yi}")

        except ValueError as error:
            print(f"Hata: {error}")
        except Exception as e:
            print(f"Bilinmeyen bir hata oluştu: {e}")

    def grafiklestirme(self):
        """
        öğrenci notları SÜTUN grafiği ile görselleştirme
        """
        try:
            if self.df is None:
                raise ValueError("Önce Veri okunmalı !")

            # grafik boyutunu ayarla
            plt.figure(figsize=(10,5))

            # x,y eksenlerini adlandırma
            plt.bar(self.df["isim"], self.df["not"]) # isim = x,  not = y   !!!!
            plt.title("Öğrenci-Not Grafiği")
            plt.xlabel("Öğrenci isimleri")
            plt.ylabel("Öğrenci Notları")

            # graifği daha düzenli gösterme
            plt.tight_layout()

            plt.show()

        except Exception as e:
            print(f"Hata: {e}")

    def calistir(self):

        # 1- veriyi okuma
        self.veri_oku()

        # 2- eğer veri yüklenmezse !!!
        if self.df is None:
            print("analiz durduruldu !")
            return

        # 3- numpy hesaplamaları
        self.numpy_ile_hesaplama()

        # 4- pandas filtrelemeleri
        self.pandas_ile_filtreleme()

        # 5- görselleştirme
        self.grafiklestirme()


# programın başlangıç noktası !!!!!
if __name__ == "__main__":

    dosya_yolu = "ogrenci_notlari.csv"
    sistem = OgrenciNotanalizSistemi(dosya_yolu)

    sistem.calistir()