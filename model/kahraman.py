from abc import abstractmethod

from model.varlik import Varlik


class Kahraman(Varlik):
    """Oyuncunun yönettiği karakter. Savaşçı ve Büyücü bu sınıftan türer."""

    SINIF_ADI = "Kahraman"
    YETENEK_ADI = "Özel Yetenek"

    def __init__(self, ad, maks_can, saldiri_gucu):
        super().__init__(ad, maks_can, saldiri_gucu)
        self._seviye = 1
        self._deneyim = 0
        self._yetenek_kullanildi = False

    @property
    def seviye(self):
        return self._seviye

    @property
    def deneyim(self):
        return self._deneyim

    def saldir(self, hedef):
        return hedef.hasar_al(self._saldiri_gucu)

    def ozel_yetenek(self, hedef):
        """Yetenek savaş başına bir kez kullanılabilir.
        Kontrol burada, yeteneğin ne yaptığı alt sınıflarda."""
        if self._yetenek_kullanildi:
            return None
        self._yetenek_kullanildi = True
        return self._yetenegi_uygula(hedef)

    @abstractmethod
    def _yetenegi_uygula(self, hedef):
        pass

    def yeni_savasa_hazirlan(self):
        self._yetenek_kullanildi = False

    def deneyim_kazan(self, miktar):
        """Deneyim ekler. Seviye atlandıysa True döner."""
        self._deneyim += miktar
        seviye_atladi = False
        while self._deneyim >= self._seviye * 50:
            self._seviye_atla()
            seviye_atladi = True
        return seviye_atladi

    def _seviye_atla(self):
        self._seviye += 1
        self._maks_can += 15
        self._saldiri_gucu += 3
        self._can = self._maks_can

    def __str__(self):
        return (f"{self._ad} ({self.SINIF_ADI}) | Seviye {self._seviye} | "
                f"Can: {self._can}/{self._maks_can} | Güç: {self._saldiri_gucu} | "
                f"Deneyim: {self._deneyim}")


class Savasci(Kahraman):
    SINIF_ADI = "Savaşçı"
    YETENEK_ADI = "Güçlü Darbe"

    def __init__(self, ad):
        super().__init__(ad, maks_can=120, saldiri_gucu=12)

    def _yetenegi_uygula(self, hedef):
        return hedef.hasar_al(self._saldiri_gucu * 2)


class Buyucu(Kahraman):
    SINIF_ADI = "Büyücü"
    YETENEK_ADI = "Ateş Topu"

    def __init__(self, ad):
        super().__init__(ad, maks_can=80, saldiri_gucu=9)

    def _yetenegi_uygula(self, hedef):
        return hedef.hasar_al(35)