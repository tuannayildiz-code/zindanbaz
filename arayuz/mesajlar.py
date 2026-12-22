from oyun.olaylar import Olay

KALIN_UNLULER = "aıouAIOU"
INCE_UNLULER = "eiöüEİÖÜ"


def yonelme(ad):
    """Türkçe ünlü uyumuna göre yönelme eki ekler: Goblin'e, Ork'a, Ejderha'ya."""
    son_unlu = next((harf for harf in reversed(ad) if harf in KALIN_UNLULER + INCE_UNLULER), "e")
    ek = "a" if son_unlu in KALIN_UNLULER else "e"
    if ad[-1] in KALIN_UNLULER + INCE_UNLULER:
        ek = "y" + ek
    return f"{ad}'{ek}"


def olay_mesaji(olay, veri):
    """Bir oyun olayını ekranda gösterilecek metne çevirir.
    (metin, tür) döner. Tür, pencerede yazının rengini seçmek için kullanılır:
    'baslik', 'bilgi', 'iyi', 'kotu', 'ozel'. Gösterilmeyecek olaylar için None döner.
    Konsol ve pencere aynı mesajları kullansın diye ayrı bir dosyada."""

    if olay == Olay.OYUN_BASLADI:
        k = veri["kahraman"]
        return (f"{k.ad} ({k.SINIF_ADI}) zindanın kapısında. Çantanda: {k.envanter}", "bilgi")

    if olay == Olay.ODAYA_GIRILDI:
        return (f"══════════ ODA {veri['numara']}/{veri['toplam']} ══════════", "baslik")

    if olay == Olay.SANDIK_ACILDI:
        return (f"Bir sandık buldun! İçinden çıkanlar: {', '.join(veri['esyalar'])}", "iyi")

    if olay == Olay.SAVAS_BASLADI:
        d = veri["dusman"]
        return (f"Bir {d.ad} belirdi! (Can: {d.can}, Davranış: {d.davranis.AD})", "kotu")

    if olay == Olay.KAHRAMAN_SALDIRDI:
        if veri["hasar"] == 0:
            return ("Iskaladın!", "bilgi")
        return (f"{yonelme(veri['dusman'].ad)} {veri['hasar']} hasar verdin.", "iyi")

    if olay == Olay.YETENEK_KULLANILDI:
        return (f"{veri['yetenek']}! {yonelme(veri['dusman'].ad)} {veri['hasar']} hasar verdin.", "ozel")

    if olay == Olay.IKSIR_ICILDI:
        return (veri["mesaj"], "iyi")

    if olay == Olay.KACMA_BASARISIZ:
        return ("Kaçamadın!", "kotu")

    if olay == Olay.KACILDI:
        return ("Kaçmayı başardın! Yoluna devam edebilirsin.", "bilgi")

    if olay == Olay.DUSMAN_OFKELENDI:
        d = veri["dusman"]
        return (f"{d.ad} öfkelendi! Artık {d.davranis.AD} davranıyor!", "kotu")

    if olay == Olay.DUSMAN_SAVUNDU:
        return (f"{veri['dusman'].ad} savunmaya geçti! Bir sonraki vuruşun yarı hasar verecek.", "bilgi")

    if olay == Olay.DUSMAN_SALDIRDI:
        d = veri["dusman"]
        if veri["hasar"] == 0:
            return (f"{d.ad} ıskaladı!", "bilgi")
        return (f"{d.ad} {d.SALDIRI_MESAJI} {veri['hasar']} hasar aldın.", "kotu")

    if olay == Olay.DUSMAN_YENILDI:
        return (f"{veri['dusman'].ad} yenildi! +{veri['deneyim']} deneyim", "iyi")

    if olay == Olay.SEVIYE_ATLANDI:
        return (f"SEVİYE ATLADIN! Artık {veri['seviye']}. seviyesin, canın tamamen doldu.", "ozel")

    if olay == Olay.OYUN_BITTI:
        if veri["kazandi"]:
            return ("TEBRİKLER! Ejderha'yı yendin ve zindandan sağ çıktın!", "ozel")
        return ("YENİLDİN... Zindan seni yuttu.", "kotu")

    return None
