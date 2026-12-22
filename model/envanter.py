from hatalar import EsyaBulunamadiError


class Envanter:
    """Kahramanın çantası. Eşyalar dışarıdan doğrudan değiştirilemez,
    sadece ekle() ve kullan() metotlarıyla."""

    def __init__(self):
        self._esyalar = []

    def ekle(self, esya):
        self._esyalar.append(esya)

    def bos_mu(self):
        return len(self._esyalar) == 0

    def ozet(self):
        """{'Can İksiri': 2, 'Güç İksiri': 1} gibi bir sözlük döner."""
        sayilar = {}
        for esya in self._esyalar:
            sayilar[esya.ad] = sayilar.get(esya.ad, 0) + 1
        return sayilar

    def kullan(self, esya_adi, kahraman):
        for esya in self._esyalar:
            if esya.ad == esya_adi:
                self._esyalar.remove(esya)
                return esya.kullan(kahraman)
        raise EsyaBulunamadiError(esya_adi)

    def __str__(self):
        if self.bos_mu():
            return "Çanta boş"
        return ", ".join(f"{ad} x{adet}" for ad, adet in self.ozet().items())
