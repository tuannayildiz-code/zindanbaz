from oyun.olaylar import Olay, OyunDinleyici


class Istatistik(OyunDinleyici):
    """Observer: Oyundaki olayları dinleyip istatistik tutar.
    Oyun sınıfı istatistikle hiç uğraşmaz; sadece olayları yayınlar."""

    def __init__(self):
        self._verilen_hasar = 0
        self._alinan_hasar = 0
        self._icilen_iksir = 0
        self._yenilen_dusman = 0
        self._kacilan_savas = 0

    def olay_al(self, olay, veri):
        if olay in (Olay.KAHRAMAN_SALDIRDI, Olay.YETENEK_KULLANILDI):
            self._verilen_hasar += veri["hasar"]
        elif olay == Olay.DUSMAN_SALDIRDI:
            self._alinan_hasar += veri["hasar"]
        elif olay == Olay.IKSIR_ICILDI:
            self._icilen_iksir += 1
        elif olay == Olay.DUSMAN_YENILDI:
            self._yenilen_dusman += 1
        elif olay == Olay.KACILDI:
            self._kacilan_savas += 1

    @property
    def verilen_hasar(self):
        return self._verilen_hasar

    @property
    def alinan_hasar(self):
        return self._alinan_hasar

    @property
    def icilen_iksir(self):
        return self._icilen_iksir

    @property
    def yenilen_dusman(self):
        return self._yenilen_dusman

    @property
    def kacilan_savas(self):
        return self._kacilan_savas

    def satirlar(self):
        """Ekranda gösterilecek (başlık, değer) çiftleri."""
        return [
            ("Yenilen düşman", self._yenilen_dusman),
            ("Kaçılan savaş", self._kacilan_savas),
            ("Verilen toplam hasar", self._verilen_hasar),
            ("Alınan toplam hasar", self._alinan_hasar),
            ("İçilen iksir", self._icilen_iksir),
        ]
