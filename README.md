# Uygulamalı Makine Öğrenmesi

Türkçe YouTube ders serisinin kodu, alıştırmaları ve çözümleri. Dil: Python.

Her derste önce bir problem, sonra fikir, sonra kod, en sonda da çalışan sonuç gelir. Kod ekranda parça parça yazılır
ve her parçadan sonra çalıştırılır. Videoda gördüğünüz kod bu depodaki kodla harfi harfine aynıdır.

> Durum: 1. dersin kodu hazır, videosu yakında. Sonraki dersler hazırlandıkça eklenecek.

## Sezonlar

1. **Veriden öğrenmek:** bilgisayarın bir formülü örneklerden kendi bulması, doğru çizmek, gradyan inişi, ilk
   sınıflandırma, karar ağaçları, kümeleme.
2. **Yapay sinir ağları:** tek nörondan kendi küçük öğrenme motorumuza, sonra PyTorch, el yazısı rakamlar, evrişimli ağlar.
3. **Dili öğrenen makine:** token'lar, gömme vektörleri, dikkat mekanizması, kendi küçük GPT'miz.
4. **Büyük dil modelleri**
5. **Üretken yapay zekâ**

Sezon içerikleri seri ilerledikçe güncellenebilir.

## Depo düzeni

Her ders bir klasördür, örneğin `ders-01-formulu-bul/`:

| Dosya | İçerik |
|---|---|
| `ders.py` | Videodaki kodun tamamı |
| `defter.ipynb` | Aynı kod, adım adım not defteri (kurulum gerektirmeden tarayıcıda açılır) |
| `alistirma.md` | Dersin alıştırmaları |
| `cozum.py` | Alıştırmaların çözümü |
| `kutuphane.py` | Aynı iş, hazır kütüphaneyle (VS Code'da sağ üstteki üçgen düğmeyle çalışır) |
| `ekran.json` | Ders ekranında hangi sayıların çizileceği |

Her dersin yayınlandığı hâli etiketlenir. Video eskise de o dersteki kodu aynı etiketle bulabilirsiniz.

## Kurulum: dersi kendi bilgisayarınızda izleyin

Videodaki gibi solda kodu, sağda canlı grafiği görürsünüz. Bir sayıyı değiştirip kaydettiğinizde program yeniden çalışır
ve grafik yenilenir.

1. **Python'u kurun:** [python.org/downloads](https://www.python.org/downloads/) sayfasını açın. Windows'ta büyük düğmenin altındaki
   "standalone installer" bağlantısıyla, macOS'ta büyük düğmeyle son sürümü indirip kurun (3.10 ya da üstü yeterli).
2. **VS Code'u kurun:** [code.visualstudio.com](https://code.visualstudio.com/)
3. **Projeyi indirin:** bu sayfanın üstündeki yeşil **Code** düğmesine, sonra **Download ZIP**'e basın. İnen dosyayı bir klasöre
   çıkarın. (Git biliyorsanız: `git clone https://github.com/karanba/makine-ogrenmesi-dersleri.git`)
4. **Klasörü açın:** VS Code'da **File → Open Folder** ile, içinde `ekran` ve `ders-01-formulu-bul` klasörleri görünen klasörü seçin.
   - "Do you trust the authors?" sorusu çıkarsa **Yes** deyin; yoksa program çalışmaz.
   - Sağ altta Python eklentisi önerilirse **Install** deyin. Çıkmazsa soldaki Extensions bölümünde "Python" (Microsoft) arayıp kurun.
5. **Dersi başlatın:** `ders-01-formulu-bul/ders.py` dosyasını açın ve **F5**'e basın. Ders ekranı kodun yanında açılır.
   İlk seferde yarım dakika sürebilir.

Durdurmak için üstteki kırmızı kareye basın (Shift+F5). İlk dersler için başka hiçbir paket gerekmez; gerekince dersin
klasöründe yazar.

**Olmadıysa:**

- *F5 başka bir şey soruyor:* Bir üst klasörü açmış olabilirsiniz. 4. adımdaki gibi `ekran` klasörünü içeren klasörü açın.
- *Python bulunamadı:* Python'u VS Code açıkken kurduysanız VS Code'u kapatıp yeniden açın.
- *VS Code kullanmak istemiyorum:* Proje klasöründe bir terminal açıp `python ekran/izle.py ders-01-formulu-bul` yazın;
  ekran tarayıcınızda açılır.
- *Hiçbir şey kurmak istemiyorum:* `defter.ipynb` dosyasını Google Colab gibi bir hizmette açabilirsiniz (grafik ekranı orada yoktur).

Ders ekranı yalnız sizin bilgisayarınızda çalışır, internete bir şey göndermez.

## Veri setleri

Yalnız kullanım izni olan veri setleri kullanılır; her birinin kaynağı dersin klasöründe yazılıdır.

## Lisans

Kod [MIT lisansıyla](LICENSE) açıktır. Dilediğiniz gibi kullanabilir, değiştirebilir ve paylaşabilirsiniz.
