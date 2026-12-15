from hatalar import ZindanbazHatasi, GecersizSecimError, EnvanterBosError
from fabrika.kahraman_factory import KahramanFactory
from fabrika.dusman_factory import DusmanFactory
from model.esya import CanIksiri, GucIksiri


def kahraman_olustur():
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


def iksir_ic(kahraman):
    """İksir menüsünü gösterir. Vazgeçilirse None döner."""
    ozet = kahraman.envanter.ozet()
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
    return kahraman.envanter.kullan(adlar[int(secim) - 1], kahraman)


def savas(kahraman, dusman):
    """Savaşı yönetir. Sonuç olarak 'kazandi', 'kaybetti' veya 'kacti' döner."""
    print(f"\nBir {dusman.ad} belirdi! (Can: {dusman.can})")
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
                mesaj = iksir_ic(kahraman)
                if mesaj is None:      # Vazgeçti, tur harcanmaz
                    continue
                print(mesaj)
            elif secim == "4":
                if kahraman.kac_dene(dusman):
                    print("Kaçmayı başardın!")
                    kahraman.savasi_bitir()
                    return "kacti"
                print("Kaçamadın!")
            else:
                raise GecersizSecimError()
        except ZindanbazHatasi as hata:
            # Oyuncunun yaptığı her türlü hata buraya düşer, tur harcanmaz
            print(hata)
            continue

        # --- Düşmanın hamlesi ---
        if dusman.hayatta_mi():
            hasar = dusman.saldir(kahraman)
            if hasar == 0:
                print(f"{dusman.ad} ıskaladı!")
            else:
                print(f"{dusman.ad} {dusman.SALDIRI_MESAJI} {hasar} hasar aldın.")

        print(f"Sen: {kahraman.can}/{kahraman.maks_can} | "
              f"{dusman.ad}: {dusman.can}/{dusman.maks_can}")

    # --- Savaşın sonucu ---
    kahraman.savasi_bitir()
    if not kahraman.hayatta_mi():
        print("\nYenildin...")
        return "kaybetti"

    print(f"\n{dusman.ad} yenildi! +{dusman.deneyim_odulu} deneyim")
    if kahraman.deneyim_kazan(dusman.deneyim_odulu):
        print("Seviye atladın!")
    return "kazandi"


def main():
    kahraman = kahraman_olustur()
    print(kahraman)
    print(f"Çanta: {kahraman.envanter}")

    # Şimdilik sabit bir sıra: Goblin, sandık, İskelet
    # (Bir sonraki adımda bunu Zindan ve Oda sınıflarına taşıyacağız)
    sonuc = savas(kahraman, DusmanFactory.olustur("goblin"))
    print(kahraman)

    if sonuc != "kaybetti":
        print("\nBir sandık buldun! İçinden Can İksiri ve Güç İksiri çıktı.")
        kahraman.envanter.ekle(CanIksiri())
        kahraman.envanter.ekle(GucIksiri())
        print(f"Çanta: {kahraman.envanter}")

        savas(kahraman, DusmanFactory.olustur("iskelet"))
        print(kahraman)


if __name__ == "__main__":
    main()