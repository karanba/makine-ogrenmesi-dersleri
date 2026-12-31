# Aynı iş, Python'un içinde hazır gelen araçla
from statistics import linear_regression

veri = [
    (-15, 5), (-5, 23), (5, 41), (10, 50),
    (20, 68), (30, 86), (40, 104),
]

c, f = zip(*veri)
kat, ek = linear_regression(c, f)
print(f"Kural: f = {kat:.1f} * c + {ek:.0f}")
