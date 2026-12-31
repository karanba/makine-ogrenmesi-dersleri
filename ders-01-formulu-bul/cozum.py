# 1. Ders alıştırmalarının çözümleri
from statistics import linear_regression


def ogren(veri, oran, tur_sayisi):
    """ders.py'deki döngünün aynısı; her turun sonundaki (kat, ek) değerlerini verir."""
    kat, ek, turlar = 0.0, 0.0, []
    for _ in range(tur_sayisi):
        for c, f in veri:
            hata = f - (kat * c + ek)
            kat += oran * hata * c
            ek += oran * hata
        turlar.append((kat, ek))
    return turlar


veri = [(-15, 5), (-5, 23), (5, 41), (10, 50), (20, 68), (30, 86), (40, 104)]

print("1) Küçük adım (oran = 0.0001)")
kat, ek = ogren(veri, 0.0001, 2000)[-1]
print(f"   2000 tur yetmiyor: f = {kat:.1f} * c + {ek:.0f}")
turlar = ogren(veri, 0.0001, 10000)
tur = next(i for i, (kat, ek) in enumerate(turlar, 1) if f"{kat:.1f} {ek:.0f}" == "1.8 32")
print(f"   Kural ilk kez {tur}. turda doğru yazılıyor.")

print("2) Büyük adım")
for oran in (0.001, 0.002):
    turlar = ogren(veri, oran, 2000)
    tur = next(i for i, (kat, ek) in enumerate(turlar, 1) if f"{kat:.1f} {ek:.0f}" == "1.8 32")
    print(f"   oran = {oran}: kural {tur}. turda doğru")
for tur, (kat, _) in enumerate(ogren(veri, 0.005, 3), 1):
    print(f"   oran = 0.005: {tur}. turda kat = {kat:.1f}")
print("   0.005 bozuluyor: sıcak örneklerde düzeltme hedefi çok aşıyor, sayılar büyüyerek kaçıyor.")

print("3) Başka bir kural")
kat, ek = ogren([(-15, 41), (-5, 21), (5, 1), (10, -9), (20, -29), (30, -49), (40, -69)], 0.001, 2000)[-1]
print(f"   f = {kat:.1f} * c + {ek:.0f}")

print("4) Bozuk termometre")
bozuk = veri[:-1] + [(40, 108)]
kat, ek = ogren(bozuk, 0.001, 2000)[-1]
print(f"   f = {kat:.2f} * c + {ek:.1f}")
for c, f in bozuk:
    print(f"   c = {c:3}: gerçek {f:3}, tahmin {kat * c + ek:6.1f}")
print("   Bütün örnekleri tutturan bir doğru artık yok; program aralarında bir yerde kalıyor.")
print("   Neden bu kural? Her turda son düzeltmeyi bozuk örnek yapıyor, kural ona doğru çekili kalıyor.")
kat, ek = ogren(bozuk[::-1], 0.001, 2000)[-1]
print(f"   Örnekleri ters sırada verince: f = {kat:.2f} * c + {ek:.1f}")
kural = linear_regression(*zip(*bozuk))
print(f"   Hazır araç sıraya bakmaz: f = {kural.slope:.2f} * c + {kural.intercept:.1f}")
print("   Bunların hangisi en iyisi? 2. dersin konusu bu.")
