from abc import ABC, abstractmethod


class Olay:
    """Oyunda yayınlanan olayların adları. Yazım hatası yapmamak için sabit olarak tutuluyor."""
    OYUN_BASLADI = "oyun_basladi"
    ODAYA_GIRILDI = "odaya_girildi"
    SANDIK_ACILDI = "sandik_acildi"
    SAVAS_BASLADI = "savas_basladi"
    KAHRAMAN_SALDIRDI = "kahraman_saldirdi"
    YETENEK_KULLANILDI = "yetenek_kullanildi"
    IKSIR_ICILDI = "iksir_icildi"
    KACMA_BASARISIZ = "kacma_basarisiz"
    KACILDI = "kacildi"
    DUSMAN_OFKELENDI = "dusman_ofkelendi"
    DUSMAN_SAVUNDU = "dusman_savundu"
    DUSMAN_SALDIRDI = "dusman_saldirdi"
    DUSMAN_YENILDI = "dusman_yenildi"
    SEVIYE_ATLANDI = "seviye_atlandi"
    DURUM_DEGISTI = "durum_degisti"
    OYUN_BITTI = "oyun_bitti"


class OyunDinleyici(ABC):
    """Observer arayüzü: Oyundaki olaylardan haberdar olmak isteyen herkes bunu uygular."""

    @abstractmethod
    def olay_al(self, olay, veri):
        pass


class OlayYayinci:
    """Observer kalıbının 'Subject' tarafı. Abonelerin listesini tutar ve
    bir olay olduğunda hepsine haber verir. Abonelerin kim olduğunu bilmez."""

    def __init__(self):
        self._dinleyiciler = []

    def abone_ol(self, dinleyici):
        if dinleyici not in self._dinleyiciler:
            self._dinleyiciler.append(dinleyici)

    def abonelikten_cik(self, dinleyici):
        if dinleyici in self._dinleyiciler:
            self._dinleyiciler.remove(dinleyici)

    def yayinla(self, olay, **veri):
        for dinleyici in list(self._dinleyiciler):
            dinleyici.olay_al(olay, veri)
