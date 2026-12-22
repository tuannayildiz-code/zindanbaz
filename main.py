import sys


def main():
    """Varsayılan olarak pencereli sürüm açılır.
    Terminalde oynamak için:  python main.py --konsol"""
    if "--konsol" in sys.argv:
        from arayuz.konsol import KonsolArayuz
        KonsolArayuz().calistir()
        return

    try:
        from arayuz.pencere import ZindanbazPenceresi
    except ImportError:
        print("tkinter bulunamadı, konsol sürümü açılıyor...")
        from arayuz.konsol import KonsolArayuz
        KonsolArayuz().calistir()
        return

    ZindanbazPenceresi().calistir()


if __name__ == "__main__":
    main()
