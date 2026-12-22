from model.dusman import Goblin, Iskelet, Ork, Ejderha


class DusmanFactory:
    """Düşman nesnelerini üretmenin tek yeri.
    Yeni bir düşman eklemek için sadece bu sözlüğe bir satır eklemek yeterli."""

    _DUSMANLAR = {
        "goblin": Goblin,
        "iskelet": Iskelet,
        "ork": Ork,
        "ejderha": Ejderha,
    }

    @classmethod
    def olustur(cls, tur):
        sinif = cls._DUSMANLAR.get(tur.lower())
        if sinif is None:
            raise ValueError(f"Bilinmeyen düşman türü: {tur}")
        return sinif()
