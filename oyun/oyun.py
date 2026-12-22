from hatalar import ZindanbazHatasi, GecersizSecimError, EnvanterBosError
from fabrika.kahraman_factory import KahramanFactory
from oyun.zindan import Zindan


class Oyun:
    """Bir oyun oturumunu baştan sona yönetir."""

    def __init__(self):
        self._kahraman = None
        self._zindan = Zindan()
        self._yenilen_dusman = 0

    # ================= ANA AKIŞ =================
    def baslat(self):
        self._kahraman = self._kahraman_olustur()
        print(f"\n{self._kahraman}")
        print(f"Çanta: {self._kahraman.envanter}")

        for oda in self._zindan:
            print(f"\n========== ODA {oda.numara}/{len(self._zindan)} ==========")

            if oda.sandik_var_mi():
                self._sandik_ac(oda)

            if oda.dusman_var_mi():
                sonuc = self._savas(oda.dusman)
                if sonuc == "kaybetti":
                    self._oyun_sonu(kazandi=False)
                    return

            if oda.numara < len(self._zindan):
                self._oda_sonrasi_menu()

        self._oyun_sonu(kazandi=True)

    # ================= KAHRAMAN =================
    def _kahraman_olustur(self):
        print("=== ZİNDANBAZ ===")

        while True:
            ad = input("Kahramanının adı: ").strip()
            if 2 <= len(ad) <= 15:
                break
            print("Ad 2 ile 15 karakter arasında olmalı.")

        while True:
            secim = input(f"Sınıf seç: {KahramanFactory.menu_metni()} > ").strip()
            try:
                return KahramanFactory.olustur(secim, ad)
            except GecersizSecimError as hata:
                print(hata)

    # ================= ODA =================
    def _sandik_ac(self, oda):
        esyalar = oda.sandigi_ac()
        adlar = ", ".join(esya.ad for esya in esyalar)
        print(f"Bir sandık buldun! İçinden çıkanlar: {adlar}")
        for esya in esyalar:
            self._kahraman.envanter.ekle(esya)

    def _oda_sonrasi_menu(self):
        while True:
            secim = input("\n[1] Sonraki odaya ilerle  [2] Çantama ve durumuma bak > ").strip()
            if secim == "1":
                return
            if secim == "2":
                print(self._kahraman)
                print(f"Çanta: {self._kahraman.envanter}")
            else:
                print(GecersizSecimError())

    # ================= SAVAŞ =================
    def _savas(self, dusman):
        """Sonuç olarak 'kazandi', 'kaybetti' veya 'kacti' döner."""
        kahraman = self._kahraman
        print(f"Bir {dusman.ad} belirdi! (Can: {dusman.can}, Davranış: {dusman.davranis.AD})")
        kahraman.yeni_savasa_hazirlan()

        while kahraman.hayatta_mi() and dusman.hayatta_mi():
            print(f"\n[1] Saldır  [2] {kahraman.YETENEK_ADI}  [3] İksir İç  [4] Kaç")
            secim = input("> ").strip()

            # --- Kahramanın hamlesi ---
            try:
                if secim == "1":
                    hasar = kahraman.saldir(dusman)
                    if hasar == 0:
                        print("Iskaladın!")
                    else:
                        print(f"{dusman.ad}'e {hasar} hasar verdin.")
                elif secim == "2":
                    hasar = kahraman.ozel_yetenek(dusman)
                    print(f"{kahraman.YETENEK_ADI}! {dusman.ad}'e {hasar} hasar verdin.")
                elif secim == "3":
                    mesaj = self._iksir_ic()
                    if mesaj is None:      # Vazgeçti, tur harcanmaz
                        continue
                    print(mesaj)
                elif secim == "4":
                    if kahraman.kac_dene(dusman):
                        print("Kaçmayı başardın! Bir sonraki odaya geçiyorsun.")
                        kahraman.savasi_bitir()
                        return "kacti"
                    print("Kaçamadın!")
                else:
                    raise GecersizSecimError()
            except ZindanbazHatasi as hata:
                print(hata)
                continue

            # --- Düşmanın hamlesi ---
            if dusman.hayatta_mi():
                onceki_davranis = dusman.davranis.AD
                hasar = dusman.saldir(kahraman)
                if dusman.davranis.AD != onceki_davranis:
                    print(f"{dusman.ad} öfkelendi! Artık {dusman.davranis.AD} davranıyor!")
                if hasar is None:
                    print(f"{dusman.ad} savunmaya geçti! Bir sonraki vuruşun yarı hasar verecek.")
                elif hasar == 0:
                    print(f"{dusman.ad} ıskaladı!")
                else:
                    print(f"{dusman.ad} {dusman.SALDIRI_MESAJI} {hasar} hasar aldın.")

            print(f"Sen: {kahraman.can}/{kahraman.maks_can} | "
                  f"{dusman.ad}: {dusman.can}/{dusman.maks_can}")

        # --- Savaşın sonucu ---
        kahraman.savasi_bitir()
        if not kahraman.hayatta_mi():
            return "kaybetti"

        self._yenilen_dusman += 1
        print(f"\n{dusman.ad} yenildi! +{dusman.deneyim_odulu} deneyim")
        if kahraman.deneyim_kazan(dusman.deneyim_odulu):
            print(f"SEVİYE ATLADIN! Artık {kahraman.seviye}. seviyesin, canın tamamen doldu.")
        return "kazandi"

    def _iksir_ic(self):
        """İksir menüsünü gösterir. Vazgeçilirse None döner."""
        envanter = self._kahraman.envanter
        ozet = envanter.ozet()
        if not ozet:
            raise EnvanterBosError()

        adlar = list(ozet)
        for no, ad in enumerate(adlar, start=1):
            print(f"  [{no}] {ad} x{ozet[ad]}")
        print("  [0] Vazgeç")

        secim = input("> ").strip()
        if secim == "0":
            return None
        if not secim.isdigit() or not 1 <= int(secim) <= len(adlar):
            raise GecersizSecimError()
        return envanter.kullan(adlar[int(secim) - 1], self._kahraman)

    # ================= OYUN SONU =================
    def _oyun_sonu(self, kazandi):
        print("\n" + "=" * 40)
        if kazandi:
            print("  TEBRİKLER! Ejderha'yı yendin ve")
            print("  zindandan sağ çıktın!")
        else:
            print("  YENİLDİN... Zindan seni yuttu.")
        print("=" * 40)
        print(self._kahraman)
        print(f"Yenilen düşman sayısı: {self._yenilen_dusman}")