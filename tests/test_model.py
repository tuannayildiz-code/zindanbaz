import unittest

from hatalar import EnvanterBosError, EsyaBulunamadiError, YetenekKullanildiError, KacamazsinError
from model.kahraman import Savasci, Buyucu
from model.dusman import Goblin, Ejderha
from model.esya import CanIksiri, GucIksiri, Kullanilabilir
from oyun.zar import Zar


class KapsullemeTestleri(unittest.TestCase):
    """Can, kurallar dışında değiştirilememeli."""

    def test_can_sifirin_altina_dusmez(self):
        kahraman = Savasci("Test")
        kahraman.hasar_al(9999)
        self.assertEqual(kahraman.can, 0)
        self.assertFalse(kahraman.hayatta_mi())

    def test_can_maksimumu_gecmez(self):
        kahraman = Savasci("Test")
        kahraman.iyiles(500)
        self.assertEqual(kahraman.can, kahraman.maks_can)

    def test_can_disaridan_degistirilemez(self):
        kahraman = Savasci("Test")
        with self.assertRaises(AttributeError):
            kahraman.can = 999

    def test_negatif_hasar_kabul_edilmez(self):
        with self.assertRaises(ValueError):
            Goblin().hasar_al(-5)

    def test_gercek_hasar_doner(self):
        goblin = Goblin()
        goblin.hasar_al(25)
        self.assertEqual(goblin.hasar_al(100), 5)  # Canı 5 kalmıştı


class SoyutlamaTestleri(unittest.TestCase):

    def test_soyut_siniftan_nesne_yaratilamaz(self):
        with self.assertRaises(TypeError):
            Kullanilabilir()


class YetenekVeSeviyeTestleri(unittest.TestCase):

    def test_yetenek_bir_savasta_bir_kez(self):
        kahraman = Buyucu("Test")
        kahraman.ozel_yetenek(Ejderha())
        with self.assertRaises(YetenekKullanildiError):
            kahraman.ozel_yetenek(Ejderha())

    def test_yeni_savasta_yetenek_yenilenir(self):
        kahraman = Buyucu("Test")
        kahraman.ozel_yetenek(Ejderha())
        kahraman.yeni_savasa_hazirlan()
        self.assertEqual(kahraman.ozel_yetenek(Ejderha()), 35)

    def test_seviye_atlama(self):
        kahraman = Savasci("Test")
        eski_maks_can = kahraman.maks_can
        self.assertTrue(kahraman.deneyim_kazan(50))
        self.assertEqual(kahraman.seviye, 2)
        self.assertEqual(kahraman.maks_can, eski_maks_can + 15)
        self.assertEqual(kahraman.can, kahraman.maks_can)


class EnvanterTestleri(unittest.TestCase):

    def test_can_iksiri_iyilestirir(self):
        kahraman = Savasci("Test")
        kahraman.hasar_al(50)
        kahraman.envanter.ekle(CanIksiri())
        kahraman.envanter.kullan("Can İksiri", kahraman)
        self.assertEqual(kahraman.can, kahraman.maks_can - 10)
        self.assertTrue(kahraman.envanter.bos_mu())

    def test_guc_iksiri_savas_sonunda_biter(self):
        kahraman = Savasci("Test")
        kahraman.envanter.ekle(GucIksiri())
        kahraman.envanter.kullan("Güç İksiri", kahraman)
        self.assertEqual(kahraman.saldiri_gucu, 17)
        kahraman.savasi_bitir()
        self.assertEqual(kahraman.saldiri_gucu, 12)

    def test_olmayan_esya_hata_verir(self):
        with self.assertRaises(EsyaBulunamadiError):
            Savasci("Test").envanter.kullan("Can İksiri", Savasci("x"))

    def test_envanter_ozeti(self):
        kahraman = Savasci("Test")
        kahraman.envanter.ekle(CanIksiri())
        kahraman.envanter.ekle(CanIksiri())
        kahraman.envanter.ekle(GucIksiri())
        self.assertEqual(kahraman.envanter.ozet(), {"Can İksiri": 2, "Güç İksiri": 1})


class KacmaTestleri(unittest.TestCase):

    def test_bosstan_kacilamaz(self):
        with self.assertRaises(KacamazsinError):
            Savasci("Test").kac_dene(Ejderha())


class SingletonTestleri(unittest.TestCase):

    def test_zar_tek_nesne(self):
        self.assertIs(Zar(), Zar())

    def test_ayni_tohum_ayni_sonuc(self):
        Zar().tohum_ayarla(42)
        ilk = [Zar().sayi(1, 100) for _ in range(5)]
        Zar().tohum_ayarla(42)
        ikinci = [Zar().sayi(1, 100) for _ in range(5)]
        self.assertEqual(ilk, ikinci)


if __name__ == "__main__":
    unittest.main()
