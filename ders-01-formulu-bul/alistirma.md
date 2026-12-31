# 1. Ders alıştırmaları

Önce `ders.py` dosyasını açın ve F5'e basın. Değişikliği yapıp kaydedince (Ctrl+S) ekran kendiliğinden yenilenir.

1. **Adımı küçültün.** `oran = 0.0001` yazın. Program 2000 turda kuralı bulabiliyor mu? Bulması için kaç tur gerekir?
2. **Adımı büyütün.** `oran = 0.002`, sonra `oran = 0.005` yazın. Hangisi daha hızlı öğreniyor, hangisi bozuluyor?
3. **Başka bir kural.** Aşağıdaki örnekleri başka bir gizli kural üretti. `veri` listesini bunlarla değiştirin ve kuralı
   programa buldurun:

   ```python
   veri = [(-15, 41), (-5, 21), (5, 1), (10, -9), (20, -29), (30, -49), (40, -69)]
   ```

4. **Bozuk bir termometre.** İlk listede yalnız `(40, 104)` örneğini `(40, 108)` yapın. Program şimdi hangi kuralı buluyor?
   Artık bütün örnekleri tam tutturan bir kural var mı?
   Aynı değişikliği `kutuphane.py` dosyasında da yapın. İki dosyanın kural yazan satırında `.1f` yerine `.2f`, `.0f` yerine
   `.1f` yazarsanız farkı görürsünüz: İkisi neden aynı kuralı söylemiyor?

Çözümler: `python cozum.py`
