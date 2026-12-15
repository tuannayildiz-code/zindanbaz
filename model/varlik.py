from abc import ABC, abstractmethod


class Varlik(ABC):
    """Oyundaki tüm karakterlerin (kahraman ve düşmanlar) ortak atası."""

    def __init__(self, ad, maks_can, saldiri_gucu):
        self._ad = ad
        self._maks_can = maks_can
        self._can = maks_can
        self._saldiri_gucu = saldiri_gucu

    # --- Sadece okunabilen özellikler (getter) ---
    @property
    def ad(self):
        return self._ad

    @property
    def can(self):
        return self._can

    @property
    def maks_can(self):
        return self._maks_can

    @property
    def saldiri_gucu(self):
        return self._saldiri_gucu

    # --- Canı değiştirmenin TEK yolu bu iki metot ---
    def hasar_al(self, miktar):
        if miktar < 0:
            raise ValueError("Hasar negatif olamaz")
        onceki_can = self._can
        self._can = max(0, self._can - miktar)
        return onceki_can - self._can

    def iyiles(self, miktar):
        if miktar < 0:
            raise ValueError("İyileşme miktarı negatif olamaz")
        self._can = min(self._maks_can, self._can + miktar)

    def hayatta_mi(self):
        return self._can > 0

    @abstractmethod
    def saldir(self, hedef):
        """Her alt sınıf kendi saldırı şeklini yazmak zorunda."""
        pass

    def __str__(self):
        return f"{self._ad} (Can: {self._can}/{self._maks_can})"