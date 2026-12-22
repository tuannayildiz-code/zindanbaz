from abc import ABC, abstractmethod


class Kullanilabilir(ABC):
    """Interface: Kullanılabilen her eşya bu iki şeyi sağlamak ZORUNDA.
    Python'da 'interface' anahtar kelimesi yok; sadece soyut metotları
    olan bir ABC sınıfı aynı işi görür."""

    AD = ""

    @abstractmethod
    def kullan(self, kahraman):
        """Eşyayı kahramana uygular, ekrana yazılacak mesajı döner."""
        pass

    @property
    def ad(self):
        return self.AD

    def __str__(self):
        return self.AD


class CanIksiri(Kullanilabilir):
    AD = "Can İksiri"
    IYILESME = 40

    def kullan(self, kahraman):
        onceki_can = kahraman.can
        kahraman.iyiles(self.IYILESME)
        kazanilan = kahraman.can - onceki_can
        return f"{self.AD} içtin, {kazanilan} can kazandın. (Can: {kahraman.can}/{kahraman.maks_can})"


class GucIksiri(Kullanilabilir):
    AD = "Güç İksiri"
    BONUS = 5

    def kullan(self, kahraman):
        kahraman.guc_bonusu_ekle(self.BONUS)
        return f"{self.AD} içtin, bu savaş boyunca gücün +{self.BONUS}! (Güç: {kahraman.saldiri_gucu})"
