"""python -m unittest discover ekran"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izle

KOK = Path(__file__).resolve().parent.parent
DERS = KOK / "ders-01-formulu-bul"


def dene(metin):
    with tempfile.TemporaryDirectory() as klasor:
        dosya = Path(klasor) / "ders.py"
        dosya.write_text(metin, encoding="utf-8")
        return izle.kos(dosya, "tur", ["kat", "ek"])


class Ekran(unittest.TestCase):
    def setUp(self):
        self.metin = (DERS / "ders.py").read_text(encoding="utf-8")

    def test_ders_kurali_bulur(self):
        s = dene(self.metin)
        self.assertEqual(s["cikti"][-3:], ["Kural: f = 1.8 * c + 32", "100 derece -> 212.0", "-40 derece -> -40.0"])
        self.assertEqual(len(s["satirlar"]), 2001)
        self.assertEqual(s["satirlar"][0], [0, 0.0, 0.0])
        self.assertEqual([round(x, 3) for x in s["satirlar"][-1]], [2000, 1.8, 31.999])

    def test_grafik_ciktiyla_ayni(self):
        s = dene(self.metin)
        for yazi in s["cikti"][:-3]:
            tur = int(yazi.split(".")[0])
            _, kat, ek = s["satirlar"][tur]
            self.assertIn(f"kat = {kat:.3f}  ek = {ek:.3f}", yazi)

    def test_buyuk_adim_tasar(self):
        s = dene(self.metin.replace("oran = 0.001", "oran = 0.01"))
        self.assertIsNone(s["hata"])
        self.assertEqual(s["satirlar"][-1][1:], [None, None])
        json.dumps(s, allow_nan=False)

    def test_hatanin_satirini_soyler(self):
        self.assertEqual(dene(self.metin.replace("tahmin = kat", "tahmin = = kat"))["hata"]["satir"], 15)
        self.assertEqual(dene(self.metin.replace("hata = f", "hata = g"))["hata"]["satir"], 16)

    def test_bitmeyen_program_durdurulur(self):
        eski, izle.EN_UZUN_SANIYE = izle.EN_UZUN_SANIYE, 2
        try:
            with tempfile.TemporaryDirectory() as klasor:
                (Path(klasor) / "ders.py").write_text("while True:\n    pass\n", encoding="utf-8")
                (Path(klasor) / "ekran.json").write_text((DERS / "ekran.json").read_text(encoding="utf-8"), encoding="utf-8")
                self.assertIn("bitmedi", izle.Ders(Path(klasor) / "ders.py").oku()["hata"]["yazi"])
        finally:
            izle.EN_UZUN_SANIYE = eski

    def test_defter_dersle_ayni(self):
        for ders in KOK.glob("ders-*"):
            defter = json.loads((ders / "defter.ipynb").read_text(encoding="utf-8"))
            kod = "\n".join("".join(h["source"]) for h in defter["cells"] if h["cell_type"] == "code")
            self.assertEqual(kod.split(), (ders / "ders.py").read_text(encoding="utf-8").split(), ders.name)

    def test_cozumler_calisir(self):
        for ad in ("cozum.py", "kutuphane.py"):
            for dosya in KOK.glob(f"ders-*/{ad}"):
                subprocess.run([sys.executable, "-X", "utf8", str(dosya)], check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    unittest.main()
