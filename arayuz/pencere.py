import tkinter as tk

from hatalar import ZindanbazHatasi
from fabrika.kahraman_factory import KahramanFactory
from oyun.oyun import Oyun
from oyun.olaylar import Olay, OyunDinleyici
from arayuz.mesajlar import olay_mesaji

# ---------------- Renkler ve yazı tipleri ----------------
ARKA_PLAN = "#1b1b2a"
PANEL = "#26263a"
PANEL_KENAR = "#3a3a55"
YAZI = "#e8e8f0"
SOLUK_YAZI = "#9a9ab5"
ALTIN = "#f0c060"
YESIL = "#5cc46a"
SARI = "#e8c547"
KIRMIZI = "#e05555"
MOR = "#b58cf0"
MAVI = "#6fa8f0"

BASLIK_FONT = ("Segoe UI", 30, "bold")
BUYUK_FONT = ("Segoe UI", 15, "bold")
NORMAL_FONT = ("Segoe UI", 11)
KUCUK_FONT = ("Segoe UI", 10)
GUNLUK_FONT = ("Consolas", 11)

ETIKET_RENKLERI = {
    "baslik": ALTIN,
    "bilgi": YAZI,
    "iyi": YESIL,
    "kotu": KIRMIZI,
    "ozel": MOR,
    "hata": SARI,
}


class CanBari(tk.Canvas):
    """Can oranına göre yeşil-sarı-kırmızı renk alan bar."""

    def __init__(self, ebeveyn, genislik=280, yukseklik=20):
        super().__init__(ebeveyn, width=genislik, height=yukseklik,
                         bg=PANEL_KENAR, highlightthickness=0)
        self._genislik = genislik
        self._yukseklik = yukseklik
        self._dolgu = self.create_rectangle(0, 0, 0, yukseklik, fill=YESIL, width=0)
        self._yazi = self.create_text(genislik // 2, yukseklik // 2, text="",
                                      fill="white", font=KUCUK_FONT)

    def guncelle(self, can, maks_can):
        oran = can / maks_can if maks_can else 0
        if oran > 0.5:
            renk = YESIL
        elif oran > 0.25:
            renk = SARI
        else:
            renk = KIRMIZI
        self.coords(self._dolgu, 0, 0, int(self._genislik * oran), self._yukseklik)
        self.itemconfig(self._dolgu, fill=renk)
        self.itemconfig(self._yazi, text=f"{can} / {maks_can}")


class ZindanbazPenceresi(OyunDinleyici):
    """Oyunun tkinter arayüzü (View + Controller).
    Observer: Oyundaki olayları dinleyip günlüğe yazar, ekranı günceller.
    Düğmelerin açık/kapalı olmasına oyunun o anki DURUMU (State) karar verir."""

    def __init__(self):
        self._oyun = None
        self._kok = tk.Tk()
        self._kok.title("Zindanbaz")
        self._kok.configure(bg=ARKA_PLAN)
        self._kok.geometry("860x680")
        self._kok.resizable(False, False)
        self._ekran = None
        self._giris_ekranini_goster()

    def calistir(self):
        self._kok.mainloop()

    # ================= YARDIMCI =================
    def _ekrani_temizle(self):
        if self._ekran is not None:
            self._ekran.destroy()
        self._ekran = tk.Frame(self._kok, bg=ARKA_PLAN)
        self._ekran.pack(fill=tk.BOTH, expand=True, padx=20, pady=16)
        return self._ekran

    def _dugme(self, ebeveyn, metin, komut, renk=PANEL_KENAR, yazi_rengi=YAZI):
        return tk.Button(ebeveyn, text=metin, command=komut, font=NORMAL_FONT,
                         bg=renk, fg=yazi_rengi, activebackground=ALTIN, activeforeground="black",
                         disabledforeground=SOLUK_YAZI, relief=tk.FLAT,
                         padx=14, pady=8, cursor="hand2")

    # ================= GİRİŞ EKRANI =================
    def _giris_ekranini_goster(self):
        ekran = self._ekrani_temizle()

        tk.Label(ekran, text="ZİNDANBAZ", font=BASLIK_FONT, fg=ALTIN, bg=ARKA_PLAN).pack(pady=(40, 4))
        tk.Label(ekran, text="Beş oda, bir ejderha. Sağ çıkabilecek misin?",
                 font=NORMAL_FONT, fg=SOLUK_YAZI, bg=ARKA_PLAN).pack(pady=(0, 30))

        kutu = tk.Frame(ekran, bg=PANEL, padx=30, pady=24,
                        highlightbackground=PANEL_KENAR, highlightthickness=1)
        kutu.pack()

        tk.Label(kutu, text="Kahramanının adı", font=NORMAL_FONT, fg=YAZI, bg=PANEL).pack(anchor=tk.W)
        self._ad_girisi = tk.Entry(kutu, font=BUYUK_FONT, width=22, bg=ARKA_PLAN, fg=YAZI,
                                   insertbackground=YAZI, relief=tk.FLAT)
        self._ad_girisi.pack(pady=(4, 18), ipady=4)
        self._ad_girisi.focus_set()

        tk.Label(kutu, text="Sınıfını seç", font=NORMAL_FONT, fg=YAZI, bg=PANEL).pack(anchor=tk.W)
        secenekler = KahramanFactory.secenekler()
        self._sinif_secimi = tk.StringVar(value=secenekler[0][0])
        for no, sinif in secenekler:
            tk.Radiobutton(kutu, text=f"{sinif.SINIF_ADI}  —  {sinif.ACIKLAMA}",
                           variable=self._sinif_secimi, value=no, font=NORMAL_FONT,
                           fg=YAZI, bg=PANEL, selectcolor=ARKA_PLAN,
                           activebackground=PANEL, activeforeground=ALTIN).pack(anchor=tk.W, pady=2)

        self._giris_hatasi = tk.Label(kutu, text="", font=KUCUK_FONT, fg=KIRMIZI, bg=PANEL)
        self._giris_hatasi.pack(pady=(12, 0))

        self._dugme(kutu, "Zindana Gir", self._oyunu_baslat,
                    renk=ALTIN, yazi_rengi="black").pack(pady=(8, 0))
        self._kok.bind("<Return>", lambda olay: self._oyunu_baslat())

    def _oyunu_baslat(self):
        try:
            self._oyun = Oyun(self._ad_girisi.get(), self._sinif_secimi.get())
        except ZindanbazHatasi as hata:
            self._giris_hatasi.configure(text=str(hata))
            return
        self._kok.unbind("<Return>")
        self._oyun_ekranini_kur()
        self._oyun.abone_ol(self)
        self._oyun.baslat()
        self._ekrani_guncelle()

    # ================= OYUN EKRANI =================
    def _oyun_ekranini_kur(self):
        ekran = self._ekrani_temizle()

        # --- Üst bilgi ---
        ust = tk.Frame(ekran, bg=ARKA_PLAN)
        ust.pack(fill=tk.X)
        self._oda_etiketi = tk.Label(ust, text="Zindanın Girişi", font=BUYUK_FONT, fg=ALTIN, bg=ARKA_PLAN)
        self._oda_etiketi.pack(side=tk.LEFT)
        self._durum_etiketi = tk.Label(ust, text="", font=NORMAL_FONT, fg=MAVI, bg=ARKA_PLAN)
        self._durum_etiketi.pack(side=tk.RIGHT)

        # --- Kahraman ve düşman panelleri ---
        paneller = tk.Frame(ekran, bg=ARKA_PLAN)
        paneller.pack(fill=tk.X, pady=12)
        self._kahraman_paneli = self._karakter_paneli(paneller)
        self._kahraman_paneli["cerceve"].pack(side=tk.LEFT)
        tk.Label(paneller, text="VS", font=BUYUK_FONT, fg=SOLUK_YAZI, bg=ARKA_PLAN).pack(side=tk.LEFT, expand=True)
        self._dusman_paneli = self._karakter_paneli(paneller)
        self._dusman_paneli["cerceve"].pack(side=tk.RIGHT)

        # --- Savaş günlüğü ---
        gunluk_cerceve = tk.Frame(ekran, bg=PANEL, highlightbackground=PANEL_KENAR, highlightthickness=1)
        gunluk_cerceve.pack(fill=tk.BOTH, expand=True)
        kaydirma = tk.Scrollbar(gunluk_cerceve)
        kaydirma.pack(side=tk.RIGHT, fill=tk.Y)
        self._gunluk = tk.Text(gunluk_cerceve, font=GUNLUK_FONT, bg=PANEL, fg=YAZI, relief=tk.FLAT,
                               wrap=tk.WORD, height=12, padx=10, pady=8, yscrollcommand=kaydirma.set)
        self._gunluk.pack(fill=tk.BOTH, expand=True)
        kaydirma.config(command=self._gunluk.yview)
        for etiket, renk in ETIKET_RENKLERI.items():
            self._gunluk.tag_configure(etiket, foreground=renk)
        self._gunluk.configure(state=tk.DISABLED)

        # --- Düğmeler ---
        self._dugme_satiri = tk.Frame(ekran, bg=ARKA_PLAN)
        self._dugme_satiri.pack(fill=tk.X, pady=(12, 0))
        kahraman = self._oyun.kahraman
        self._dugmeler = {
            "saldir": self._dugme(self._dugme_satiri, "⚔ Saldır", lambda: self._islem(self._oyun.saldir)),
            "ozel_yetenek": self._dugme(self._dugme_satiri, f"✦ {kahraman.YETENEK_ADI}",
                                        lambda: self._islem(self._oyun.ozel_yetenek)),
            "iksir_ic": self._dugme(self._dugme_satiri, "⚗ İksir İç", self._iksir_menusu_ac),
            "kac": self._dugme(self._dugme_satiri, "↩ Kaç", lambda: self._islem(self._oyun.kac)),
            "ilerle": self._dugme(self._dugme_satiri, "Sonraki Oda ➜", lambda: self._islem(self._oyun.ilerle),
                                  renk=ALTIN, yazi_rengi="black"),
        }
        for anahtar in ("saldir", "ozel_yetenek", "iksir_ic", "kac"):
            self._dugmeler[anahtar].pack(side=tk.LEFT, padx=(0, 8))
        self._dugmeler["ilerle"].pack(side=tk.RIGHT)

    def _karakter_paneli(self, ebeveyn):
        cerceve = tk.Frame(ebeveyn, bg=PANEL, padx=16, pady=12,
                           highlightbackground=PANEL_KENAR, highlightthickness=1)
        ad = tk.Label(cerceve, text="", font=BUYUK_FONT, fg=YAZI, bg=PANEL, anchor=tk.W, width=22)
        ad.pack(anchor=tk.W)
        alt = tk.Label(cerceve, text="", font=KUCUK_FONT, fg=SOLUK_YAZI, bg=PANEL, anchor=tk.W)
        alt.pack(anchor=tk.W, pady=(0, 6))
        bar = CanBari(cerceve)
        bar.pack(anchor=tk.W)
        detay = tk.Label(cerceve, text="", font=KUCUK_FONT, fg=YAZI, bg=PANEL, anchor=tk.W, justify=tk.LEFT)
        detay.pack(anchor=tk.W, pady=(6, 0))
        return {"cerceve": cerceve, "ad": ad, "alt": alt, "bar": bar, "detay": detay}

    # ================= KULLANICI İŞLEMLERİ =================
    def _islem(self, fonksiyon):
        """Her düğme işini buradan yapar: oyuncunun hatası varsa günlüğe yazılır, oyun çökmez."""
        try:
            fonksiyon()
        except ZindanbazHatasi as hata:
            self._gunluge_yaz(str(hata), "hata")
        self._ekrani_guncelle()

    def _iksir_menusu_ac(self):
        ozet = self._oyun.kahraman.envanter.ozet()
        if not ozet:
            # Çanta boşsa motor EnvanterBosError fırlatır, _islem bunu günlüğe yazar
            self._islem(lambda: self._oyun.iksir_ic(None))
            return
        menu = tk.Menu(self._kok, tearoff=0, font=NORMAL_FONT)
        for ad, adet in ozet.items():
            menu.add_command(label=f"{ad}  x{adet}",
                             command=lambda secilen=ad: self._islem(lambda: self._oyun.iksir_ic(secilen)))
        dugme = self._dugmeler["iksir_ic"]
        menu.tk_popup(dugme.winfo_rootx(), dugme.winfo_rooty() - 30 * len(ozet))

    # ================= OBSERVER =================
    def olay_al(self, olay, veri):
        mesaj = olay_mesaji(olay, veri)
        if mesaj is not None:
            metin, tur = mesaj
            self._gunluge_yaz(metin, tur)
        if olay == Olay.ODAYA_GIRILDI:
            self._oda_etiketi.configure(text=f"ODA {veri['numara']} / {veri['toplam']}")
        if olay == Olay.OYUN_BITTI:
            self._sonuclari_goster(veri["kazandi"])

    def _gunluge_yaz(self, metin, tur="bilgi"):
        self._gunluk.configure(state=tk.NORMAL)
        self._gunluk.insert(tk.END, metin + "\n", tur)
        self._gunluk.see(tk.END)
        self._gunluk.configure(state=tk.DISABLED)

    # ================= EKRANI GÜNCELLEME =================
    def _ekrani_guncelle(self):
        oyun = self._oyun
        k = oyun.kahraman

        # Kahraman paneli
        p = self._kahraman_paneli
        p["ad"].configure(text=k.ad)
        p["alt"].configure(text=f"{k.SINIF_ADI}  •  Seviye {k.seviye}  •  Deneyim {k.deneyim}/{k.seviye * 50}")
        p["bar"].guncelle(k.can, k.maks_can)
        p["detay"].configure(text=f"Güç: {k.saldiri_gucu}\nÇanta: {k.envanter}")

        # Düşman paneli
        d = oyun.dusman
        p = self._dusman_paneli
        if d is None:
            p["ad"].configure(text="—", fg=SOLUK_YAZI)
            p["alt"].configure(text="Etrafta düşman yok")
            p["bar"].guncelle(0, 1)
            p["detay"].configure(text="")
        else:
            p["ad"].configure(text=d.ad, fg=KIRMIZI if d.BOSS_MU else YAZI)
            p["alt"].configure(text=f"Davranış: {d.davranis.AD}" + ("  •  BOSS" if d.BOSS_MU else ""))
            p["bar"].guncelle(d.can, d.maks_can)
            p["detay"].configure(text=f"Güç: {d.saldiri_gucu}")

        # State: düğmeler o anki duruma göre açılıp kapanır
        self._durum_etiketi.configure(text=f"Durum: {oyun.durum.AD}")
        izinli = oyun.izinli_islemler()
        for anahtar, dugme in self._dugmeler.items():
            dugme.configure(state=tk.NORMAL if anahtar in izinli else tk.DISABLED)

    # ================= OYUN SONU =================
    def _sonuclari_goster(self, kazandi):
        self._gunluge_yaz("─" * 44, "baslik")
        for baslik, deger in self._oyun.istatistik.satirlar():
            self._gunluge_yaz(f"{baslik:<22}: {deger}", "bilgi")
        self._gunluge_yaz(f"{'Ulaşılan seviye':<22}: {self._oyun.kahraman.seviye}", "bilgi")

        for dugme in self._dugmeler.values():
            dugme.pack_forget()
        self._dugme(self._dugme_satiri, "↻ Yeniden Oyna", self._giris_ekranini_goster,
                    renk=ALTIN, yazi_rengi="black").pack(side=tk.RIGHT)
        self._dugme(self._dugme_satiri, "Çıkış", self._kok.destroy).pack(side=tk.RIGHT, padx=8)
        self._oda_etiketi.configure(text="ZAFER!" if kazandi else "YENİLGİ", fg=YESIL if kazandi else KIRMIZI)
