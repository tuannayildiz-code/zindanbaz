from abc import ABC, abstractmethod

from oyun.zar import Zar


class DusmanDavranisi(ABC):
    """Strategy arayüzü: Düşmanın kendi turunda ne yapacağına karar verir.
    Hamle sonucunda verilen hasarı döner. Düşman savunma yaptıysa None döner."""

    AD = ""

    @abstractmethod
    def hamle_yap(self, dusman, hedef):
        pass


class AgresifDavranis(DusmanDavranisi):
    """Her tur saldırır."""

    AD = "Agresif"

    def hamle_yap(self, dusman, hedef):
        return dusman.vur(hedef)


class TemkinliDavranis(DusmanDavranisi):
    """Canı %30'un altına düşünce yarı yarıya ihtimalle savunmaya geçer."""

    AD = "Temkinli"

    def hamle_yap(self, dusman, hedef):
        cani_az = dusman.can < dusman.maks_can * 0.3
        if cani_az and Zar().sans(50):
            dusman.savunmaya_gec()
            return None
        return dusman.vur(hedef)
