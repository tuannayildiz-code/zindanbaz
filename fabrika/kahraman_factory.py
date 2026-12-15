from model.kahraman import Savasci, Buyucu


class KahramanFactory:
    """Menüdeki seçime göre doğru kahraman sınıfını üretir."""

    _SINIFLAR = {
        "1": Savasci,
        "2": Buyucu,
    }

    @classmethod
    def menu_metni(cls):
        """Örn: '[1] Savaşçı  [2] Büyücü' — menü de sözlükten otomatik oluşur."""
        return "  ".join(f"[{no}] {sinif.SINIF_ADI}" for no, sinif in cls._SINIFLAR.items())

    @classmethod
    def olustur(cls, secim, ad):
        sinif = cls._SINIFLAR.get(secim)
        if sinif is None:
            raise ValueError("Geçersiz sınıf seçimi")
        return sinif(ad)