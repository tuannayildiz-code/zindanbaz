from model.varlik import Varlik
from davranis.dusman_davranisi import AgresifDavranis, TemkinliDavranis


class Dusman(Varlik):
    """Bilgisayarın yönettiği karakterlerin ortak atası.
    Turunda ne yapacağına kendisi değil, sahip olduğu DAVRANIŞ nesnesi karar verir."""

    SALDIRI_MESAJI = "saldırdı!"
    BOSS_MU = False

    def __init__(self, ad, maks_can, saldiri_gucu, deneyim_odulu, davranis):
        super().__init__(ad, maks_can, saldiri_gucu)
        self._deneyim_odulu = deneyim_odulu
        self._davranis = davranis
        self._savunmada = False

    @property
    def deneyim_odulu(self):
        return self._deneyim_odulu

    @property
    def davranis(self):
        return self._davranis

    def davranis_degistir(self, yeni_davranis):
        """Strategy'nin asıl gücü: davranış oyun sırasında değiştirilebilir."""
        self._davranis = yeni_davranis

    # --- Turda yapılabilecekler ---
    def saldir(self, hedef):
        """Düşmanın turu. Ne yapılacağına davranış nesnesi karar verir."""
        return self._davranis.hamle_yap(self, hedef)

    def vur(self, hedef):
        return self._normal_vurus(hedef)

    def savunmaya_gec(self):
        self._savunmada = True

    def hasar_al(self, miktar):
        """Savunmadaysa gelen hasar yarıya iner (Varlik'taki metodu eziyoruz)."""
        if self._savunmada:
            miktar = miktar // 2
            self._savunmada = False
        return super().hasar_al(miktar)


class Goblin(Dusman):
    SALDIRI_MESAJI = "paslı hançerini savurdu!"

    def __init__(self):
        super().__init__("Goblin", maks_can=30, saldiri_gucu=6, deneyim_odulu=20,
                         davranis=AgresifDavranis())


class Iskelet(Dusman):
    SALDIRI_MESAJI = "kemik kılıcıyla vurdu!"

    def __init__(self):
        super().__init__("İskelet", maks_can=40, saldiri_gucu=8, deneyim_odulu=30,
                         davranis=TemkinliDavranis())


class Ork(Dusman):
    SALDIRI_MESAJI = "dev baltasını indirdi!"

    def __init__(self):
        super().__init__("Ork", maks_can=60, saldiri_gucu=11, deneyim_odulu=45,
                         davranis=AgresifDavranis())


class Ejderha(Dusman):
    SALDIRI_MESAJI = "ateş püskürdü!"
    BOSS_MU = True

    def __init__(self):
        super().__init__("Ejderha", maks_can=145, saldiri_gucu=16, deneyim_odulu=100,
                         davranis=TemkinliDavranis())

    def saldir(self, hedef):
        """Canı yarıya inince öfkelenir: davranışını Agresif'e çevirir."""
        if self.can <= self.maks_can / 2 and not isinstance(self._davranis, AgresifDavranis):
            self.davranis_degistir(AgresifDavranis())
        return super().saldir(hedef)
