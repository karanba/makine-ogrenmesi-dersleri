"""Dersi çalıştırır, kodu, çıktıyı ve değişkenlerin grafiğini tarayıcıda gösterir.

    python ekran/izle.py ders-01-formulu-bul

Ders dosyasını değiştirip kaydedin: ekran kendiliğinden yenilenir. Durdurmak için Ctrl+C.
Yalnız Python'un kendi kütüphanesini kullanır, kurulacak paket yoktur. Sayfa yalnız sizin bilgisayarınızda açılır.
"""
import argparse
import contextlib
import io
import json
import math
import platform
import subprocess
import sys
import threading
import time
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BURASI = Path(__file__).resolve().parent
EN_UZUN_SANIYE = 60
EN_COK_NOKTA = 4000


# ---- Dersi çalıştıran bölüm (ayrı bir işlemde çalışır; ders takılırsa ekran takılmaz)

def calistir(kod, kanca=None):
    ortam, cikti = {"__name__": "__main__"}, io.StringIO()
    with contextlib.redirect_stdout(cikti):
        basla = time.perf_counter()
        sys.settrace(kanca)
        try:
            exec(kod, ortam)
        finally:
            sys.settrace(None)
            sure = time.perf_counter() - basla
    return cikti.getvalue(), sure, ortam


def izleyici(dosya, sayac, adlar, satirlar):
    """Sayaç yeni tura geçince bir önceki turun son değerlerini yazar. İlk satır başlangıç değerleridir (tur 0)."""
    durum = {"tur": 0}

    def yaz(degerler):
        if all(isinstance(degerler.get(ad), (int, float)) for ad in adlar):
            satirlar.append([durum["tur"], *(float(degerler[ad]) for ad in adlar)])

    def kanca(cerceve, olay, _):
        if cerceve.f_code.co_filename != dosya or cerceve.f_code.co_name != "<module>":
            return None
        tur = cerceve.f_globals.get(sayac, 0)
        if tur != durum["tur"]:
            yaz(cerceve.f_globals)
            durum["tur"] = tur
        return kanca

    return kanca, yaz


def hata_yazisi(hata, dosya):
    """Hatanın ders dosyasındaki satırı ve Python'un kendi mesajı."""
    if isinstance(hata, SyntaxError):
        satir = hata.lineno
    else:
        satir = next((k.lineno for k in reversed(traceback.extract_tb(hata.__traceback__)) if k.filename == dosya), None)
    return {"satir": satir, "yazi": f"{type(hata).__name__}: {hata}"}


def kos(ders, sayac, adlar):
    metin, satirlar = ders.read_text(encoding="utf-8"), []
    sonuc = {"cikti": [], "sureMs": None, "satirlar": satirlar, "hata": None}
    try:
        kod = compile(metin, ders.name, "exec")
        cikti, sure, _ = calistir(kod)  # süre izlemesiz ölçülür, izleme programı yavaşlatır
        sonuc.update(cikti=cikti.splitlines(), sureMs=round(sure * 1000, 1))
        kanca, yaz = izleyici(ders.name, sayac, adlar, satirlar)
        yaz(calistir(kod, kanca)[2])
    except BaseException as hata:  # ders ne hata verirse versin ekranda görünsün
        sonuc["hata"] = hata_yazisi(hata, ders.name)
    if len(satirlar) > EN_COK_NOKTA:
        adim = math.ceil(len(satirlar) / EN_COK_NOKTA)
        sonuc["satirlar"] = satirlar[:-1:adim] + satirlar[-1:]
    # JSON'da sonsuz ve tanımsız sayı yoktur; ekran bunları "taştı" diye gösterir
    sonuc["satirlar"] = [[s if math.isfinite(s) else None for s in satir] for satir in sonuc["satirlar"]]
    return sonuc


# ---- Ekran

class Ders:
    def __init__(self, dosya):
        self.dosya, self.kilit, self.zaman, self.veri = dosya, threading.Lock(), None, None
        self.ayar = json.loads((dosya.parent / "ekran.json").read_text(encoding="utf-8"))

    def oku(self, yeniden=False):
        """Dosya değiştiyse ya da istendiyse dersi çalıştırır, yoksa eldeki sonucu verir."""
        with self.kilit:
            zaman = self.dosya.stat().st_mtime_ns
            if yeniden or zaman != self.zaman:
                self.veri, self.zaman = {**self.kos(), "surum": str(time.time_ns())}, zaman
                self.bildir()
            return self.veri

    def kos(self):
        adlar = [g["degisken"] for g in self.ayar["grafikler"]]
        komut = [sys.executable, "-X", "utf8", str(Path(__file__).resolve()), "--kos", self.ayar["sayac"], ",".join(adlar), str(self.dosya)]
        ortak = {"dosya": self.dosya.name, "kod": self.dosya.read_text(encoding="utf-8").splitlines(), "python": platform.python_version(), **self.ayar}
        try:
            islem = subprocess.run(komut, capture_output=True, encoding="utf-8", timeout=EN_UZUN_SANIYE, cwd=self.dosya.parent)
            return {**ortak, **json.loads(islem.stdout)}
        except subprocess.TimeoutExpired:
            yazi = f"Program {EN_UZUN_SANIYE} saniyede bitmedi, durduruldu. Bitmeyen bir döngü olabilir."
        except json.JSONDecodeError:
            yazi = "Program beklenmedik biçimde kapandı. " + islem.stderr.strip()[-300:]
        return {**ortak, "cikti": [], "sureMs": None, "satirlar": [], "hata": {"satir": None, "yazi": yazi}}

    def bildir(self):
        v = self.veri
        print(f"[{time.strftime('%H:%M:%S')}] " + (f"Hata: {v['hata']['yazi']}" if v["hata"] else f"Çalıştı ({v['sureMs']} ms). " + (v["cikti"][-1] if v["cikti"] else "")), flush=True)


def sunucu(ders, kapi):
    class Istek(BaseHTTPRequestHandler):
        def do_GET(self):
            # Yalnız bu bilgisayardan açılan sayfaya cevap verir
            if self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost"):
                return self.send_error(403)
            yol = self.path.split("?")[0]
            if yol == "/":
                self.cevap("text/html", (BURASI / "sayfa.html").read_bytes())
            elif yol in ("/veri", "/calistir"):
                self.cevap("application/json", json.dumps(ders.oku(yol == "/calistir"), ensure_ascii=False).encode())
            else:
                self.send_error(404)

        def cevap(self, tur, govde):
            self.send_response(200)
            self.send_header("Content-Type", tur + "; charset=utf-8")
            self.send_header("Content-Length", str(len(govde)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(govde)

        def log_message(self, *_):
            pass

    class Sunucu(ThreadingHTTPServer):
        # Windows bu izinle iki programı aynı kapıya bağlar ve sayfa yerine öteki program açılabilir
        allow_reuse_address = sys.platform != "win32"

    for deneme in (kapi, 0):  # kapı doluysa boş bir tanesi seçilir
        try:
            return Sunucu(("127.0.0.1", deneme), Istek)
        except OSError:
            continue
    sys.exit("Ekran açılamadı: boş bir kapı bulunamadı.")


def ders_bul(yol):
    dosya = yol / "ders.py" if yol.is_dir() else yol
    if not (dosya.parent / "ekran.json").exists():
        dersler = sorted(p.parent for p in BURASI.parent.glob("ders-*/ekran.json"))
        if not dersler:
            sys.exit("Ders klasörü bulunamadı.")
        print(f"{yol} bir ders dosyası değil; {dersler[0].name} açılıyor.")
        dosya = dersler[0] / "ders.py"
    return dosya.resolve()


def main():
    p = argparse.ArgumentParser(description="Dersi ekranda izle")
    p.add_argument("ders", type=Path, nargs="?", default=Path("."), help="ders klasörü ya da dosyası")
    p.add_argument("--kapi", type=int, default=8917)
    p.add_argument("--tarayici-acma", action="store_true", help="sayfayı kendin aç (VS Code kendisi açar)")
    a = p.parse_args()
    ders = Ders(ders_bul(a.ders))
    s = sunucu(ders, a.kapi)
    adres = f"http://127.0.0.1:{s.server_port}/"
    print(f"Ders: {ders.dosya.parent.name}/{ders.dosya.name}\nEkran hazır: {adres}\nDosyayı değiştirip kaydedin, ekran yenilenir.", flush=True)
    if not a.tarayici_acma:
        webbrowser.open(adres)
    with contextlib.suppress(KeyboardInterrupt):
        s.serve_forever()


if __name__ == "__main__":
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["--kos"]:
        _, _, sayac, adlar, dosya = sys.argv
        print(json.dumps(kos(Path(dosya), sayac, adlar.split(",")), ensure_ascii=False))
    else:
        main()
