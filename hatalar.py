class ZindanbazHatasi(Exception):
    """Oyundaki tüm özel hataların atası.
    Bunu yakalayan bir except bloğu, alttaki bütün hataları da yakalar."""
    pass


class GecersizSecimError(ZindanbazHatasi):
    def __init__(self):
        super().__init__("Geçersiz seçim, menüdeki numaralardan birini yaz.")


class EnvanterBosError(ZindanbazHatasi):
    def __init__(self):
        super().__init__("Çantan boş, içecek iksirin yok!")


class EsyaBulunamadiError(ZindanbazHatasi):
    def __init__(self, esya_adi):
        super().__init__(f"Çantanda {esya_adi} yok!")


class YetenekKullanildiError(ZindanbazHatasi):
    def __init__(self, yetenek_adi):
        super().__init__(f"{yetenek_adi} bu savaşta zaten kullanıldı!")


class KacamazsinError(ZindanbazHatasi):
    def __init__(self, dusman_adi):
        super().__init__(f"{dusman_adi}'dan kaçamazsın! Savaşmak zorundasın.")


class GecersizIslemError(ZindanbazHatasi):
    """Oyunun o anki durumunda yapılamayacak bir işlem istendiğinde (State kalıbı)."""
    def __init__(self, durum_adi, islem):
        super().__init__(f"{durum_adi} sırasında {islem} yapamazsın.")


class GecersizAdError(ZindanbazHatasi):
    def __init__(self):
        super().__init__("Kahraman adı 2 ile 15 karakter arasında olmalı.")
