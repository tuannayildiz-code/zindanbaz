from fabrika.kahraman_factory import KahramanFactory
from fabrika.dusman_factory import DusmanFactory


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
        except ValueError:
            print("Geçersiz seçim, listedeki numaralardan birini yaz.")


def savas(kahraman, dusman):
    print(f"\nBir {dusman.ad} belirdi! (Can: {dusman.can})")
    kahraman.yeni_savasa_hazirlan()

    while kahraman.hayatta_mi() and dusman.hayatta_mi():
        print(f"\n[1] Saldır  [2] {kahraman.YETENEK_ADI}")
        secim = input("> ").strip()

        # --- Kahramanın hamlesi ---
        if secim == "1":
            hasar = kahraman.saldir(dusman)
            if hasar == 0:
                print("Iskaladın!")
            else:
                print(f"{dusman.ad}'e {hasar} hasar verdin.")
        elif secim == "2":
            hasar = kahraman.ozel_yetenek(dusman)
            if hasar is None:
                print("Bu yeteneği bu savaşta zaten kullandın!")
                continue
            print(f"{kahraman.YETENEK_ADI}! {dusman.ad}'e {hasar} hasar verdin.")
        else:
            print("Geçersiz seçim, 1 veya 2 yaz.")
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
    if kahraman.hayatta_mi():
        print(f"\n{dusman.ad} yenildi! +{dusman.deneyim_odulu} deneyim")
        if kahraman.deneyim_kazan(dusman.deneyim_odulu):
            print("Seviye atladın!")
    else:
        print("\nYenildin...")


def main():
    kahraman = kahraman_olustur()
    print(kahraman)

    # Şimdilik iki düşmanla arka arkaya savaşalım
    for tur in ["goblin", "iskelet"]:
        if not kahraman.hayatta_mi():
            break
        savas(kahraman, DusmanFactory.olustur(tur))
        print(kahraman)


if __name__ == "__main__":
    main()