from hatalar import ZindanbazHatasi, GecersizSecimError
from fabrika.kahraman_factory import KahramanFactory
from oyun.oyun import Oyun
from oyun.olaylar import OyunDinleyici
from arayuz.mesajlar import olay_mesaji


class KonsolArayuz(OyunDinleyici):
    """Oyunu terminalde oynatır. Observer: oyundaki olayları dinleyip ekrana yazar."""

    def __init__(self):
        self._oyun = None

    def calistir(self):
        while True:
            self._tek_oyun()
            cevap = input("\nTekrar oynamak ister misin? [e/h] > ").strip().lower()
            if cevap != "e":
                print("Görüşmek üzere, kahraman!")
                break

    # --- Observer ---
    def olay_al(self, olay, veri):
        mesaj = olay_mesaji(olay, veri)
        if mesaj is not None:
            print(mesaj[0])

    # --- Bir oyun ---
    def _tek_oyun(self):
        self._oyun = self._oyun_kur()
        self._oyun.abone_ol(self)
        self._oyun.baslat()

        while not self._oyun.bitti_mi():
            try:
                self._sira_oyuncuda()
            except ZindanbazHatasi as hata:
                print(hata)

        self._sonuclari_goster()

    def _oyun_kur(self):
        print("=== ZİNDANBAZ ===")
        while True:
            ad = input("Kahramanının adı: ").strip()
            if Oyun.ad_gecerli_mi(ad):
                break
            print("Ad 2 ile 15 karakter arasında olmalı.")
        while True:
            secim = input(f"Sınıf seç: {KahramanFactory.menu_metni()} > ").strip()
            try:
                return Oyun(ad, secim)
            except ZindanbazHatasi as hata:
                print(hata)

    def _sira_oyuncuda(self):
        oyun = self._oyun
        kahraman = oyun.kahraman
        izinli = oyun.izinli_islemler()

        if "ilerle" in izinli:
            secim = input("\n[1] Sonraki odaya ilerle  [2] Çantama ve durumuma bak > ").strip()
            if secim == "1":
                oyun.ilerle()
            elif secim == "2":
                print(kahraman)
                print(f"Çanta: {kahraman.envanter}")
            else:
                raise GecersizSecimError()
            return

        # Savaş durumu
        dusman = oyun.dusman
        print(f"\nSen: {kahraman.can}/{kahraman.maks_can} | {dusman.ad}: {dusman.can}/{dusman.maks_can}")
        secim = input(f"[1] Saldır  [2] {kahraman.YETENEK_ADI}  [3] İksir İç  [4] Kaç > ").strip()
        if secim == "1":
            oyun.saldir()
        elif secim == "2":
            oyun.ozel_yetenek()
        elif secim == "3":
            esya_adi = self._iksir_sec()
            if esya_adi is not None:
                oyun.iksir_ic(esya_adi)
        elif secim == "4":
            oyun.kac()
        else:
            raise GecersizSecimError()

    def _iksir_sec(self):
        """Seçilen iksirin adını döner. Vazgeçilirse None. Çanta boşsa motor hata verir."""
        ozet = self._oyun.kahraman.envanter.ozet()
        if not ozet:
            self._oyun.iksir_ic(None)   # Motor EnvanterBosError fırlatır
        adlar = list(ozet)
        for no, ad in enumerate(adlar, start=1):
            print(f"  [{no}] {ad} x{ozet[ad]}")
        print("  [0] Vazgeç")
        secim = input("> ").strip()
        if secim == "0":
            return None
        if not secim.isdigit() or not 1 <= int(secim) <= len(adlar):
            raise GecersizSecimError()
        return adlar[int(secim) - 1]

    def _sonuclari_goster(self):
        print("\n" + "=" * 40)
        print(self._oyun.kahraman)
        for baslik, deger in self._oyun.istatistik.satirlar():
            print(f"{baslik:<22}: {deger}")
        print("=" * 40)
