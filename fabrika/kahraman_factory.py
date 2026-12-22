from hatalar import GecersizSecimError
from model.kahraman import Savasci, Buyucu
from model.esya import CanIksiri


class KahramanFactory:
    """Menüdeki seçime göre doğru kahraman sınıfını üretir
    ve başlangıç donanımını verir."""

    _SINIFLAR = {
        "1": Savasci,
        "2": Buyucu,
    }

    @classmethod
    def menu_metni(cls):
        """Örn: '[1] Savaşçı  [2] Büyücü' — menü de sözlükten otomatik oluşur."""
        return "  ".join(f"[{no}] {sinif.SINIF_ADI}" for no, sinif in cls._SINIFLAR.items())

    @classmethod
    def secenekler(cls):
        """Arayüzlerin seçim ekranını kurması için: [(no, sınıf), ...]"""
        return list(cls._SINIFLAR.items())

    @classmethod
    def olustur(cls, secim, ad):
        sinif = cls._SINIFLAR.get(secim)
        if sinif is None:
            raise GecersizSecimError()
        kahraman = sinif(ad)
        kahraman.envanter.ekle(CanIksiri())   # Herkes 1 Can İksiri ile başlar
        return kahraman
