from model.varlik import Varlik


class Dusman(Varlik):
    """Bilgisayarın yönettiği karakterlerin ortak atası."""

    SALDIRI_MESAJI = "saldırdı!"
    BOSS_MU = False

    def __init__(self, ad, maks_can, saldiri_gucu, deneyim_odulu):
        super().__init__(ad, maks_can, saldiri_gucu)
        self._deneyim_odulu = deneyim_odulu

    @property
    def deneyim_odulu(self):
        return self._deneyim_odulu

    def saldir(self, hedef):
        return self._normal_vurus(hedef)


class Goblin(Dusman):
    SALDIRI_MESAJI = "paslı hançerini savurdu!"

    def __init__(self):
        super().__init__("Goblin", maks_can=30, saldiri_gucu=6, deneyim_odulu=20)


class Iskelet(Dusman):
    SALDIRI_MESAJI = "kemik kılıcıyla vurdu!"

    def __init__(self):
        super().__init__("İskelet", maks_can=40, saldiri_gucu=8, deneyim_odulu=30)


class Ork(Dusman):
    SALDIRI_MESAJI = "dev baltasını indirdi!"

    def __init__(self):
        super().__init__("Ork", maks_can=60, saldiri_gucu=11, deneyim_odulu=45)


class Ejderha(Dusman):
    SALDIRI_MESAJI = "ateş püskürdü!"
    BOSS_MU = True

    def __init__(self):
        super().__init__("Ejderha", maks_can=130, saldiri_gucu=14, deneyim_odulu=100)