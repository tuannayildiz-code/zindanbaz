from abc import ABC, abstractmethod

from hatalar import GecersizIslemError


class OyunDurumu(ABC):
    """State kalıbı: Oyunun o anki durumu hangi işlemlerin yapılabileceğini belirler.
    Varsayılan olarak hiçbir işleme izin verilmez; her durum sadece kendi
    izin verdiği işlemleri ezer (override)."""

    AD = ""

    def __init__(self, oyun):
        self._oyun = oyun

    @abstractmethod
    def izinli_islemler(self):
        """Arayüzün hangi düğmeleri açacağını bilmesi için."""
        pass

    def ilerle(self):
        raise GecersizIslemError(self.AD, "ilerlemek")

    def saldir(self):
        raise GecersizIslemError(self.AD, "saldırmak")

    def ozel_yetenek(self):
        raise GecersizIslemError(self.AD, "özel yetenek kullanmak")

    def iksir_ic(self, esya_adi):
        raise GecersizIslemError(self.AD, "iksir içmek")

    def kac(self):
        raise GecersizIslemError(self.AD, "kaçmak")


class KesifDurumu(OyunDurumu):
    """Odalar arasında dolaşılan durum. Sadece ilerlenebilir."""

    AD = "Keşif"

    def izinli_islemler(self):
        return {"ilerle"}

    def ilerle(self):
        self._oyun._sonraki_odaya_gec()


class SavasDurumu(OyunDurumu):
    """Bir düşmanla savaşılan durum. İlerlenemez, sadece savaş hamleleri yapılır."""

    AD = "Savaş"

    def izinli_islemler(self):
        return {"saldir", "ozel_yetenek", "iksir_ic", "kac"}

    def saldir(self):
        self._oyun._kahraman_saldirir()

    def ozel_yetenek(self):
        self._oyun._kahraman_yetenek_kullanir()

    def iksir_ic(self, esya_adi):
        self._oyun._kahraman_iksir_icer(esya_adi)

    def kac(self):
        self._oyun._kahraman_kacmayi_dener()


class OyunBittiDurumu(OyunDurumu):
    """Oyun bitti; hiçbir işlem yapılamaz."""

    AD = "Oyun sonu"

    def izinli_islemler(self):
        return set()
