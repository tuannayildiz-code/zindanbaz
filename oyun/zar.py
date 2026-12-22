import random


class Zar:
    """Oyundaki tüm rastgele sayılar buradan gelir.
    Singleton: Zar() kaç kez çağrılırsa çağrılsın hep AYNI nesne döner."""

    _ornek = None

    def __new__(cls):
        if cls._ornek is None:
            cls._ornek = super().__new__(cls)
            cls._ornek._rastgele = random.Random()
        return cls._ornek

    def sayi(self, en_az, en_cok):
        """en_az ile en_cok arasında (ikisi de dahil) rastgele tam sayı."""
        return self._rastgele.randint(en_az, en_cok)

    def sans(self, yuzde):
        """Verilen yüzde ihtimalle True döner. Örn: sans(10) -> %10 ihtimalle True."""
        return self._rastgele.random() * 100 < yuzde

    def tohum_ayarla(self, tohum):
        """Testlerde hep aynı 'rastgele' sonuçları almak için."""
        self._rastgele.seed(tohum)
