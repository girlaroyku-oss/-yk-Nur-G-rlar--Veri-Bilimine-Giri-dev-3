import statistics
import random
from collections import defaultdict

# -------------------------
# Veri seti
# -------------------------
kitaplar = [
    {"isim": "Veri Bilimi 101", "yazar": "Ali", "tur": "Bilim", "satis": 1200, "yil": 2021},
    {"isim": "Python ile Yapay Zeka", "yazar": "Ayşe", "tur": "Bilim", "satis": 950, "yil": 2020},
    {"isim": "İstatistik Temelleri", "yazar": "Ali", "tur": "Akademik", "satis": 700, "yil": 2019},
    {"isim": "Makine Öğrenmesi", "yazar": "Can", "tur": "Bilim", "satis": 1800, "yil": 2022},
    {"isim": "Veri Görselleştirme", "yazar": "Deniz", "tur": "Sanat", "satis": 400, "yil": 2018},
    {"isim": "Matematiksel Modelleme", "yazar": "Ali", "tur": "Akademik", "satis": 1500, "yil": 2021},
    {"isim": "Bilgi Toplumu", "yazar": "Ayşe", "tur": "Sosyal", "satis": 600, "yil": 2022}
]

# -------------------------
# 1. Fonksiyonlar
# -------------------------
def en_cok_satan(kitaplar):
    return max(kitaplar, key=lambda k: k["satis"])

def yazar_satislari(kitaplar):
    satislar = defaultdict(int)
    for k in kitaplar:
        satislar[k["yazar"]] += k["satis"]
    return dict(satislar)

# -------------------------
# 2. Liste ve Küme İşlemleri
# -------------------------
turler = {k["tur"] for k in kitaplar}
fazla_satan = [k["isim"] for k in kitaplar if k["satis"] > 1000]

# -------------------------
# 3. Lambda / Filter / Map
# -------------------------
sonrasi = list(filter(lambda k: k["yil"] > 2020, kitaplar))  # 2020 sonrası çıkan
artirilmis = list(map(lambda k: k["satis"] * 1.1, kitaplar))  # satışlar %10 artırılmış
sirali = sorted(kitaplar, key=lambda k: k["satis"], reverse=True)  # satışa göre sıralı

# -------------------------
# 4. İstatistiksel Analiz
# -------------------------
satis_listesi = [k["satis"] for k in kitaplar]
ortalama = statistics.mean(satis_listesi)
standart_sapma = statistics.stdev(satis_listesi)

# En çok satış yapan tür
tur_satislari = defaultdict(int)
for k in kitaplar:
    tur_satislari[k["tur"]] += k["satis"]
en_cok_satan_tur = max(tur_satislari, key=tur_satislari.get)

# -------------------------
# 5. Train/Test Simülasyonu
# -------------------------
train = random.sample(kitaplar, int(0.7 * len(kitaplar)))
test = [k for k in kitaplar if k not in train]

train_ortalama = statistics.mean([k["satis"] for k in train])
test_ustunde = [k for k in test if k["satis"] > train_ortalama]

# -------------------------
# Çıktılar
# -------------------------
print("En çok satan kitap:", en_cok_satan(kitaplar))
print("Yazar satışları:", yazar_satislari(kitaplar))
print("Türler:", turler)
print("1000’den fazla satan kitaplar:", fazla_satan)
print("2020 sonrası çıkan:", [k["isim"] for k in sonrasi])
print("Satışlar %10 artırılmış:", artirilmis)
print("Satışa göre sıralı:", [k["isim"] for k in sirali])
print("Ortalama satış:", ortalama)
print("Standart sapma:", standart_sapma)
print("En çok satış yapan tür:", en_cok_satan_tur)
print("--- Train/Test ---")
print("Train ortalama satış:", train_ortalama)
print("Test setinde ortalamanın üstünde olanlar:", [k["isim"] for k in test_ustunde])
