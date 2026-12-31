# Ders 1: Formülü bilgisayar bulsun
# Kuralı yazmıyoruz. Program yalnız örneklere bakıyor.

veri = [  # (c: santigrat, f: fahrenhayt)
    (-15, 5), (-5, 23), (5, 41), (10, 50),
    (20, 68), (30, 86), (40, 104),
]

kat = 0.0     # santigradı kaçla çarpalım?
ek = 0.0      # üstüne kaç ekleyelim?
oran = 0.001  # her hatada ne kadar düzeltelim?

for tur in range(1, 2001):
    for c, f in veri:
        tahmin = kat * c + ek
        hata = f - tahmin
        kat += oran * hata * c
        ek += oran * hata
    if tur in (1, 10, 100, 500, 1000, 2000):
        print(f"{tur:4}. tur: kat = {kat:.3f}  ek = {ek:.3f}")

print(f"Kural: f = {kat:.1f} * c + {ek:.0f}")

for c in (100, -40):  # hiç görmediği iki sıcaklık
    print(f"{c} derece -> {kat * c + ek:.1f}")
