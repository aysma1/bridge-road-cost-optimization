import threading
import math
import matplotlib.pyplot as plt

def maaliyet_hesapla(x, fiyat):
    return (x / 100) * fiyat

nehir = 600
yol = 800
kopru_maaliyet = 40000
yol_maaliyet = 20000

min_maaliyet = float('inf')
min_k_uzunluk = 0
min_y_uzunluk = 0
min_k_fiyat = 0
min_y_fiyat = 0
maaliyetler = []

for i in range(800):
    kopru_uzunluk = math.sqrt(nehir**2 + i**2)
    maaliyet_kopru = maaliyet_hesapla(kopru_uzunluk, kopru_maaliyet)
    maaliyet_yol = maaliyet_hesapla(yol - i, yol_maaliyet)
    maaliyet_toplam = maaliyet_kopru + maaliyet_yol
    maaliyetler.append(maaliyet_toplam)

    if maaliyet_toplam < min_maaliyet:
        min_maaliyet = maaliyet_toplam
        min_k_uzunluk = kopru_uzunluk
        min_y_uzunluk = yol - i
        min_k_fiyat = maaliyet_kopru
        min_y_fiyat = maaliyet_yol
    
print(f"\n\nSingle Threaded\nMinimum maaliyet = {min_maaliyet:.2f} $\nKöprü uzunluğu = {min_k_uzunluk:.2f}\nYol uzunluğu = {min_y_uzunluk}\nKöprü Fiyat = {min_k_fiyat:.2f} $\nYol Fiyat = {min_y_fiyat} $\n\n")

plt.figure(figsize=(10, 6))
plt.plot(range(800), maaliyetler, label="Toplam Maliyet")

plt.title('Single Threaded Köprü ve Yol Yapımının Toplam Maliyeti')
plt.xlabel('i (Yol Kısalığı)')
plt.ylabel('Toplam Maliyet ($)')
plt.grid(True)
plt.legend()
plt.show()

def kopru_uzunluk_bulma(nehir, i, kopru):
    kopru[i] = math.sqrt(nehir**2 + i**2)

def yol_uzunluk_bulma(yol, i, yolDizi):
    yolDizi[i] = yol - i

def maaliyet_hesapla_guncelle(i, kopru, yolDizi, kopru_maaliyet, yol_maaliyet, sonuc, lock):
    kopru_uzunluk = kopru[i]
    yol_uzunluk = yolDizi[i]
    maaliyet_kopru = maaliyet_hesapla(kopru_uzunluk, kopru_maaliyet)
    maaliyet_yol = maaliyet_hesapla(yol_uzunluk, yol_maaliyet)
    maaliyet_toplam = maaliyet_kopru + maaliyet_yol

    with lock:
        sonuc[i] = (maaliyet_toplam, kopru_uzunluk, yol_uzunluk, maaliyet_kopru, maaliyet_yol)

kopru = [None] * 800
yolDizi = [None] * 800
sonuc = [None] * 800
threadskontrol = []
lock = threading.Lock()

for i in range(800):
    threadKopru = threading.Thread(target=kopru_uzunluk_bulma, args=(nehir, i, kopru))
    threadYol = threading.Thread(target=yol_uzunluk_bulma, args=(yol, i, yolDizi))

    threadskontrol.append(threadKopru)
    threadskontrol.append(threadYol)

    threadKopru.start()
    threadYol.start()

for thread in threadskontrol:
    thread.join()

threadskontrol = []

for i in range(800):
    threadMaaliyet = threading.Thread(target=maaliyet_hesapla_guncelle, args=(i, kopru, yolDizi, kopru_maaliyet, yol_maaliyet, sonuc, lock))
    threadskontrol.append(threadMaaliyet)
    threadMaaliyet.start()

for thread in threadskontrol:
    thread.join()

min_maaliyet = float('inf')
min_k_uzunluk = 0
min_y_uzunluk = 0
min_k_fiyat = 0
min_y_fiyat = 0

maaliyetler.clear()

for i in range(800):
    if sonuc[i] is not None:
        maaliyet_toplam, kopru_uzunluk, yol_uzunluk, maaliyet_kopru, maaliyet_yol = sonuc[i]
        maaliyetler.append(maaliyet_toplam)

        if maaliyet_toplam < min_maaliyet:
            min_maaliyet = maaliyet_toplam
            min_k_uzunluk = kopru_uzunluk
            min_y_uzunluk = yol_uzunluk
            min_k_fiyat = maaliyet_kopru
            min_y_fiyat = maaliyet_yol

print(f"\nMulti Threaded\nMinimum maaliyet = {min_maaliyet:.2f} $\nKöprü uzunluğu = {min_k_uzunluk:.2f}\nYol uzunluğu = {min_y_uzunluk}\nKöprü Fiyat = {min_k_fiyat:.2f} $\nYol Fiyat = {min_y_fiyat} $\n\n")

plt.figure(figsize=(10, 6))
plt.plot(range(800), maaliyetler, label="Toplam Maliyet")

plt.title('Multi Threaded Köprü ve Yol Yapımının Toplam Maliyeti')
plt.xlabel('i (Yol Kısalığı)')
plt.ylabel('Toplam Maliyet ($)')
plt.grid(True)
plt.legend()
plt.show()
