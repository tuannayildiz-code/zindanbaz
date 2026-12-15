from oyun.oyun import Oyun


def main():
    while True:
        Oyun().baslat()
        cevap = input("\nTekrar oynamak ister misin? [e/h] > ").strip().lower()
        if cevap != "e":
            print("Görüşmek üzere, kahraman!")
            break


if __name__ == "__main__":
    main()