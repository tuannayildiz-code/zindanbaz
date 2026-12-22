from hatalar import GecersizAdError, EnvanterBosError
from fabrika.kahraman_factory import KahramanFactory
from oyun.zindan import Zindan
from oyun.olaylar import Olay, OlayYayinci
from oyun.istatistik import Istatistik
from oyun.durumlar import KesifDurumu, SavasDurumu, OyunBittiDurumu


class Oyun:
    """Oyunun beyni (Model). Ekrana hiçbir şey YAZMAZ, kullanıcıdan hiçbir şey OKUMAZ.
    Olanları OlayYayinci ile duyurur (Observer); ne yapılabileceğine
    o anki durum nesnesi karar verir (State).
    Bu sayede aynı oyun hem konsolda hem pencerede çalışabiliyor."""

    @staticmethod
    def ad_gecerli_mi(ad):
        return 2 <= len(ad.strip()) <= 15

    def __init__(self, kahraman_adi, sinif_secimi):
        if not Oyun.ad_gecerli_mi(kahraman_adi):
            raise GecersizAdError()
        self._kahraman = KahramanFactory.olustur(sinif_secimi, kahraman_adi.strip())
        self._zindan = Zindan()
        self._oda_sirasi = iter(self._zindan)
        self._oda = None
        self._dusman = None
        self._kazandi = None

        self._yayinci = OlayYayinci()
        self._istatistik = Istatistik()
        self._yayinci.abone_ol(self._istatistik)

        self._durum = KesifDurumu(self)

    # ================= DIŞARIDAN OKUNABİLENLER =================
    @property
    def kahraman(self):
        return self._kahraman

    @property
    def dusman(self):
        return self._dusman

    @property
    def oda(self):
        return self._oda

    @property
    def oda_sayisi(self):
        return len(self._zindan)

    @property
    def durum(self):
        return self._durum

    @property
    def istatistik(self):
        return self._istatistik

    @property
    def kazandi(self):
        return self._kazandi

    def bitti_mi(self):
        return isinstance(self._durum, OyunBittiDurumu)

    def izinli_islemler(self):
        return self._durum.izinli_islemler()

    # ================= OBSERVER =================
    def abone_ol(self, dinleyici):
        self._yayinci.abone_ol(dinleyici)

    def baslat(self):
        """Arayüz abone olduktan sonra çağrılır."""
        self._yayinci.yayinla(Olay.OYUN_BASLADI, kahraman=self._kahraman)

    # ================= OYUNCUNUN YAPABİLECEKLERİ =================
    # Hepsi işi o anki DURUM nesnesine devreder (State kalıbı).
    def ilerle(self):
        self._durum.ilerle()

    def saldir(self):
        self._durum.saldir()

    def ozel_yetenek(self):
        self._durum.ozel_yetenek()

    def iksir_ic(self, esya_adi):
        self._durum.iksir_ic(esya_adi)

    def kac(self):
        self._durum.kac()

    # ================= DURUM NESNELERİNİN ÇAĞIRDIĞI İÇ METOTLAR =================
    def _durum_degistir(self, yeni_durum):
        self._durum = yeni_durum
        self._yayinci.yayinla(Olay.DURUM_DEGISTI, durum=yeni_durum.AD)

    def _sonraki_odaya_gec(self):
        self._oda = next(self._oda_sirasi)
        self._yayinci.yayinla(Olay.ODAYA_GIRILDI, numara=self._oda.numara, toplam=self.oda_sayisi)

        if self._oda.sandik_var_mi():
            esyalar = self._oda.sandigi_ac()
            for esya in esyalar:
                self._kahraman.envanter.ekle(esya)
            self._yayinci.yayinla(Olay.SANDIK_ACILDI, esyalar=[esya.ad for esya in esyalar])

        if self._oda.dusman_var_mi():
            self._dusman = self._oda.dusman
            self._kahraman.yeni_savasa_hazirlan()
            self._yayinci.yayinla(Olay.SAVAS_BASLADI, dusman=self._dusman)
            self._durum_degistir(SavasDurumu(self))

    def _kahraman_saldirir(self):
        hasar = self._kahraman.saldir(self._dusman)
        self._yayinci.yayinla(Olay.KAHRAMAN_SALDIRDI, hasar=hasar, dusman=self._dusman)
        self._tur_sonu()

    def _kahraman_yetenek_kullanir(self):
        hasar = self._kahraman.ozel_yetenek(self._dusman)
        self._yayinci.yayinla(Olay.YETENEK_KULLANILDI, yetenek=self._kahraman.YETENEK_ADI,
                              hasar=hasar, dusman=self._dusman)
        self._tur_sonu()

    def _kahraman_iksir_icer(self, esya_adi):
        if self._kahraman.envanter.bos_mu():
            raise EnvanterBosError()
        mesaj = self._kahraman.envanter.kullan(esya_adi, self._kahraman)
        self._yayinci.yayinla(Olay.IKSIR_ICILDI, esya=esya_adi, mesaj=mesaj)
        self._tur_sonu()

    def _kahraman_kacmayi_dener(self):
        if self._kahraman.kac_dene(self._dusman):
            self._kahraman.savasi_bitir()
            self._yayinci.yayinla(Olay.KACILDI, dusman=self._dusman)
            self._dusman = None
            self._durum_degistir(KesifDurumu(self))
        else:
            self._yayinci.yayinla(Olay.KACMA_BASARISIZ)
            self._tur_sonu()

    def _tur_sonu(self):
        """Kahraman hamlesini yaptıktan sonra: düşman öldü mü? Değilse sıra düşmanda."""
        dusman = self._dusman
        if not dusman.hayatta_mi():
            self._savas_kazanildi()
            return

        onceki_davranis = dusman.davranis.AD
        hasar = dusman.saldir(self._kahraman)
        if dusman.davranis.AD != onceki_davranis:
            self._yayinci.yayinla(Olay.DUSMAN_OFKELENDI, dusman=dusman)
        if hasar is None:
            self._yayinci.yayinla(Olay.DUSMAN_SAVUNDU, dusman=dusman)
        else:
            self._yayinci.yayinla(Olay.DUSMAN_SALDIRDI, dusman=dusman, hasar=hasar)

        if not self._kahraman.hayatta_mi():
            self._kahraman.savasi_bitir()
            self._oyunu_bitir(kazandi=False)

    def _savas_kazanildi(self):
        dusman = self._dusman
        self._kahraman.savasi_bitir()
        self._yayinci.yayinla(Olay.DUSMAN_YENILDI, dusman=dusman, deneyim=dusman.deneyim_odulu)
        if self._kahraman.deneyim_kazan(dusman.deneyim_odulu):
            self._yayinci.yayinla(Olay.SEVIYE_ATLANDI, seviye=self._kahraman.seviye)
        self._dusman = None

        if dusman.BOSS_MU:
            self._oyunu_bitir(kazandi=True)
        else:
            self._durum_degistir(KesifDurumu(self))

    def _oyunu_bitir(self, kazandi):
        self._kazandi = kazandi
        self._durum_degistir(OyunBittiDurumu(self))
        self._yayinci.yayinla(Olay.OYUN_BITTI, kazandi=kazandi)
