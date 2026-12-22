"""Oyunu her sınıfla yüzlerce kez otomatik oynatıp kazanma oranını ölçer.
Oyun dengesini (can, güç değerleri) ayarlamak için kullanıldı.

Çalıştırmak için:  python denge_simulasyonu.py
"""
from oyun.oyun import Oyun

OYUN_SAYISI = 500


def bot_oynat(sinif_secimi):
    """Basit ama mantıklı oynayan bir bot: yeteneğini ilk turda kullanır,
    canı %35'in altına düşünce Can İksiri içer, gerisinde saldırır."""
    oyun = Oyun("Bot", sinif_secimi)
    while not oyun.bitti_mi():
        if "ilerle" in oyun.izinli_islemler():
            oyun.ilerle()
            continue
        kahraman = oyun.kahraman
        if kahraman.can < kahraman.maks_can * 0.35 and "Can İksiri" in kahraman.envanter.ozet():
            oyun.iksir_ic("Can İksiri")
        elif not kahraman._yetenek_kullanildi:
            oyun.ozel_yetenek()
        else:
            oyun.saldir()
    return oyun.kazandi


if __name__ == "__main__":
    for secim, ad in [("1", "Savaşçı"), ("2", "Büyücü")]:
        kazanilan = sum(bot_oynat(secim) for _ in range(OYUN_SAYISI))
        print(f"{ad:<8}: {OYUN_SAYISI} oyunda {kazanilan} zafer  (%{100 * kazanilan / OYUN_SAYISI:.0f})")
