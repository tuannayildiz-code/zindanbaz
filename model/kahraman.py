from abc import abstractmethod

from hatalar import YetenekKullanildiError, KacamazsinError
from model.varlik import Varlik
from model.envanter import Envanter
from oyun.zar import Zar


class Kahraman(Varlik):
    """Oyuncunun yönettiği karakter. Savaşçı ve Büyücü bu sınıftan türer."""

    SINIF_ADI = "Kahraman"
    YETENEK_ADI = "Özel Yetenek"
    ACIKLAMA = ""

    def __init__(self, ad, maks_can, saldiri_gucu):
        super().__init__(ad, maks_can, saldiri_gucu)
        self._seviye = 1
        self._deneyim = 0
        self._yetenek_kullanildi = False
        self._guc_bonusu = 0
        self._envanter = Envanter()

    @property
    def seviye(self):
        return self._seviye

    @property
    def deneyim(self):
        return self._deneyim

    @property
    def envanter(self):
        return self._envanter

    @property
    def saldiri_gucu(self):
        """Varlik'taki property'yi eziyoruz (override): Güç İksiri bonusu da eklensin."""
        return self._saldiri_gucu + self._guc_bonusu

    # --- Savaş hamleleri ---
    def saldir(self, hedef):
        return self._normal_vurus(hedef)

    def ozel_yetenek(self, hedef):
        """Yetenek savaş başına bir kez kullanılabilir.
        Kontrol burada, yeteneğin ne yaptığı alt sınıflarda."""
        if self._yetenek_kullanildi:
            raise YetenekKullanildiError(self.YETENEK_ADI)
        self._yetenek_kullanildi = True
        return self._yetenegi_uygula(hedef)

    @abstractmethod
    def _yetenegi_uygula(self, hedef):
        pass

    def kac_dene(self, dusman):
        """Boss'tan kaçılamaz. Diğerlerinde %50 şans. Başarılıysa True döner."""
        if dusman.BOSS_MU:
            raise KacamazsinError(dusman.ad)
        return Zar().sans(50)

    def guc_bonusu_ekle(self, miktar):
        self._guc_bonusu += miktar

    # --- Savaş başı / sonu ---
    def yeni_savasa_hazirlan(self):
        self._yetenek_kullanildi = False
        self._guc_bonusu = 0

    def savasi_bitir(self):
        self._guc_bonusu = 0

    # --- Deneyim ve seviye ---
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
                f"Can: {self._can}/{self._maks_can} | Güç: {self.saldiri_gucu} | "
                f"Deneyim: {self._deneyim}")


class Savasci(Kahraman):
    SINIF_ADI = "Savaşçı"
    YETENEK_ADI = "Güçlü Darbe"
    ACIKLAMA = "Yüksek can, sağlam vuruş. Güçlü Darbe: 2 kat hasar."

    def __init__(self, ad):
        super().__init__(ad, maks_can=110, saldiri_gucu=12)

    def _yetenegi_uygula(self, hedef):
        return hedef.hasar_al(self.saldiri_gucu * 2)


class Buyucu(Kahraman):
    SINIF_ADI = "Büyücü"
    YETENEK_ADI = "Ateş Topu"
    ACIKLAMA = "Daha az can, güçlü büyü. Ateş Topu: 35 hasar, ıskalamaz."

    def __init__(self, ad):
        super().__init__(ad, maks_can=100, saldiri_gucu=12)

    def _yetenegi_uygula(self, hedef):
        return hedef.hasar_al(35)
