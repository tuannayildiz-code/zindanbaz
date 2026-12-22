import unittest

from hatalar import GecersizSecimError, GecersizIslemError, GecersizAdError, EnvanterBosError
from fabrika.dusman_factory import DusmanFactory
from fabrika.kahraman_factory import KahramanFactory
from model.dusman import Goblin, Ejderha, Iskelet
from model.kahraman import Savasci
from davranis.dusman_davranisi import AgresifDavranis, TemkinliDavranis
from oyun.olaylar import Olay, OlayYayinci, OyunDinleyici
from oyun.oyun import Oyun
from oyun.zar import Zar


class FactoryTestleri(unittest.TestCase):

    def test_dusman_uretir(self):
        self.assertIsInstance(DusmanFactory.olustur("goblin"), Goblin)
        self.assertIsInstance(DusmanFactory.olustur("EJDERHA"), Ejderha)

    def test_bilinmeyen_dusman(self):
        with self.assertRaises(ValueError):
            DusmanFactory.olustur("vampir")

    def test_kahraman_baslangic_iksiriyle_gelir(self):
        kahraman = KahramanFactory.olustur("1", "Test")
        self.assertIsInstance(kahraman, Savasci)
        self.assertEqual(kahraman.envanter.ozet(), {"Can İksiri": 1})

    def test_gecersiz_sinif(self):
        with self.assertRaises(GecersizSecimError):
            KahramanFactory.olustur("9", "Test")


class StrategyTestleri(unittest.TestCase):

    def test_dusmanlarin_baslangic_davranislari(self):
        self.assertIsInstance(Goblin().davranis, AgresifDavranis)
        self.assertIsInstance(Iskelet().davranis, TemkinliDavranis)

    def test_ejderha_cani_yariya_inince_ofkelenir(self):
        ejderha = Ejderha()
        ejderha.hasar_al(ejderha.maks_can // 2 + 1)
        ejderha.saldir(Savasci("Test"))
        self.assertIsInstance(ejderha.davranis, AgresifDavranis)

    def test_savunmada_hasar_yariya_iner(self):
        iskelet = Iskelet()
        iskelet.savunmaya_gec()
        self.assertEqual(iskelet.hasar_al(20), 10)
        self.assertEqual(iskelet.hasar_al(20), 20)  # Savunma tek vuruşluk


class SahteDinleyici(OyunDinleyici):
    def __init__(self):
        self.olaylar = []

    def olay_al(self, olay, veri):
        self.olaylar.append(olay)


class ObserverTestleri(unittest.TestCase):

    def test_abonelere_haber_verilir(self):
        yayinci = OlayYayinci()
        a, b = SahteDinleyici(), SahteDinleyici()
        yayinci.abone_ol(a)
        yayinci.abone_ol(b)
        yayinci.yayinla("deneme")
        self.assertEqual(a.olaylar, ["deneme"])
        self.assertEqual(b.olaylar, ["deneme"])

    def test_abonelikten_cikan_haber_almaz(self):
        yayinci = OlayYayinci()
        a = SahteDinleyici()
        yayinci.abone_ol(a)
        yayinci.abonelikten_cik(a)
        yayinci.yayinla("deneme")
        self.assertEqual(a.olaylar, [])

    def test_istatistik_hasari_sayar(self):
        oyun = Oyun("Test", "1")
        oyun.ilerle()        # Oda 1: Goblin
        goblin = oyun.dusman
        oyun.saldir()        # Tek vuruş Goblin'i öldüremez (en fazla 16 hasar)
        self.assertEqual(oyun.istatistik.verilen_hasar, goblin.maks_can - goblin.can)


class StateTestleri(unittest.TestCase):

    def setUp(self):
        Zar().tohum_ayarla(7)
        self.oyun = Oyun("Test", "1")
        self.dinleyici = SahteDinleyici()
        self.oyun.abone_ol(self.dinleyici)

    def test_kesifte_saldirilamaz(self):
        with self.assertRaises(GecersizIslemError):
            self.oyun.saldir()

    def test_savasta_ilerlenemez(self):
        self.oyun.ilerle()
        self.assertEqual(self.oyun.durum.AD, "Savaş")
        with self.assertRaises(GecersizIslemError):
            self.oyun.ilerle()

    def test_dusman_yenilince_kesife_donulur(self):
        self.oyun.ilerle()
        while self.oyun.dusman is not None:
            self.oyun.saldir()
        self.assertEqual(self.oyun.durum.AD, "Keşif")
        self.assertIn(Olay.DUSMAN_YENILDI, self.dinleyici.olaylar)

    def test_bos_cantayla_iksir_icilemez(self):
        self.oyun.ilerle()
        self.oyun.iksir_ic("Can İksiri")
        with self.assertRaises(EnvanterBosError):
            self.oyun.iksir_ic("Can İksiri")

    def test_gecersiz_ad(self):
        with self.assertRaises(GecersizAdError):
            Oyun("A", "1")

    def test_oyun_sonuna_kadar_oynanabilir(self):
        adim = 0
        while not self.oyun.bitti_mi():
            adim += 1
            self.assertLess(adim, 500)
            if "ilerle" in self.oyun.izinli_islemler():
                self.oyun.ilerle()
            else:
                self.oyun.saldir()
        self.assertEqual(self.oyun.durum.AD, "Oyun sonu")
        self.assertEqual(self.oyun.izinli_islemler(), set())
        self.assertIn(Olay.OYUN_BITTI, self.dinleyici.olaylar)


if __name__ == "__main__":
    unittest.main()
