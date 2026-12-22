class Oda:
    """Zindandaki tek bir oda. İçinde bir düşman, bir sandık ya da ikisi birden olabilir."""

    def __init__(self, numara, dusman=None, esyalar=None):
        self._numara = numara
        self._dusman = dusman
        self._esyalar = esyalar if esyalar is not None else []

    @property
    def numara(self):
        return self._numara

    @property
    def dusman(self):
        return self._dusman

    def dusman_var_mi(self):
        return self._dusman is not None

    def sandik_var_mi(self):
        return len(self._esyalar) > 0

    def sandigi_ac(self):
        """Sandıktaki eşyaları verir ve sandığı boşaltır (ikinci kez açılamaz)."""
        esyalar = self._esyalar
        self._esyalar = []
        return esyalar
