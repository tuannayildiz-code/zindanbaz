# Zindanbaz

Python ile yazılmış, beş odalı bir zindanda geçen sıra tabanlı bir RPG oyunu.
YBS203 Nesneye Yönelik Programlama dersi dönem projesi.

**Hazırlayan:** Tuanna YILDIZ (030425052)

![Sınıf diyagramı](docs/uml/1_sinif_diyagrami_model.png)

## Oyun

Bir kahraman yarat (Savaşçı ya da Büyücü), zindanın beş odasından geç, düşmanları yen, sandıklardan iksir topla ve son odadaki Ejderha'yı yen. Her düşmanın kendine göre bir davranışı var: Goblin ve Ork her tur saldırıyor, İskelet canı azalınca savunuyor, Ejderha ise canı yarıya inince öfkelenip saldırganlaşıyor.

## Çalıştırma

Python 3.10 veya üstü yeterli, ek kütüphane gerekmiyor.

```bash
python main.py            # Pencereli sürüm (tkinter)
python main.py --konsol   # Terminal sürümü
python -m unittest -v     # 32 birim testi
python denge_simulasyonu.py   # Oyunu yüzlerce kez otomatik oynatıp kazanma oranını ölçer
```

## Klasör yapısı

```
zindanbaz/
├── main.py                  Programın giriş noktası
├── hatalar.py               Oyuna özel hata sınıfları
├── denge_simulasyonu.py     Oyun dengesi simülasyonu
├── model/                   Karakterler ve eşyalar
│   ├── varlik.py            Varlik (tüm karakterlerin soyut atası)
│   ├── kahraman.py          Kahraman, Savasci, Buyucu
│   ├── dusman.py            Dusman, Goblin, Iskelet, Ork, Ejderha
│   ├── esya.py              Kullanilabilir (interface), CanIksiri, GucIksiri
│   └── envanter.py          Envanter (çanta)
├── davranis/
│   └── dusman_davranisi.py  Strategy: AgresifDavranis, TemkinliDavranis
├── fabrika/
│   ├── dusman_factory.py    Factory
│   └── kahraman_factory.py  Factory
├── oyun/
│   ├── oyun.py              Oyunun beyni (ekrandan bağımsız)
│   ├── durumlar.py          State: KesifDurumu, SavasDurumu, OyunBittiDurumu
│   ├── olaylar.py           Observer: OlayYayinci, OyunDinleyici
│   ├── istatistik.py        Observer: istatistikleri tutan dinleyici
│   ├── zindan.py, oda.py    Zindan ve odalar (Iterator)
│   └── zar.py               Singleton: tüm rastgele sayılar
├── arayuz/
│   ├── pencere.py           tkinter arayüzü
│   ├── konsol.py            Terminal arayüzü
│   └── mesajlar.py          İki arayüzün ortak mesajları
├── tests/                   Birim testleri
└── docs/
    ├── SRS.md               Yazılım Gereksinim Dokümanı
    └── uml/                 UML diyagramları (kaynak dosyaları ve resimleri)
```

## Kullanılan OOP kavramları

| Kavram | Projede nerede |
|---|---|
| **Kapsülleme** | Can, güç gibi alanlar `_` ile gizli, sadece `@property` ile okunuyor. Can sadece `hasar_al()` ve `iyiles()` ile değişiyor, sıfırın altına düşmüyor, maksimumu geçmiyor. |
| **Kalıtım** | `Varlik → Kahraman → Savasci / Buyucu` ve `Varlik → Dusman → Goblin / Iskelet / Ork / Ejderha`. Hata sınıfları da `ZindanbazHatasi`'ndan türüyor. |
| **Polimorfizm** | `saldir()`, `ozel_yetenek()`, `kullan()` her sınıfta farklı çalışıyor. `Kahraman.saldiri_gucu` property'si `Varlik`'takini eziyor (Güç İksiri bonusu). |
| **Soyutlama** | `Varlik`, `Kahraman`, `Dusman`, `OyunDurumu` soyut sınıflar (`ABC`, `@abstractmethod`). |
| **Interface** | `Kullanilabilir`, `DusmanDavranisi`, `OyunDinleyici`. Python'da `interface` anahtar kelimesi olmadığı için sadece soyut metotları olan `ABC` sınıfları kullanıldı. |
| **Kompozisyon** | Kahraman bir `Envanter`'e, Oyun bir `Zindan`'a, Zindan `Oda`'lara sahip. |
| **Hata yönetimi** | `hatalar.py`'deki özel hata sınıfları. Arayüzler tek bir `except ZindanbazHatasi` ile oyuncunun bütün hatalarını yakalıyor. |
| **`__str__`, `__iter__`, `__len__`** | Nesnelerin yazdırılması ve zindanın `for` ile dolaşılması. |

## Kullanılan tasarım kalıpları

| Kalıp | Sınıflar | Neden |
|---|---|---|
| **Factory** | `DusmanFactory`, `KahramanFactory` | Nesne oluşturma tek yerde. Yeni bir düşman eklemek için sadece sözlüğe bir satır ekleniyor. |
| **Singleton** | `Zar` | Oyundaki bütün rastgelelik tek bir nesneden geliyor. Testlerde `tohum_ayarla()` ile sonuçlar sabitlenebiliyor. |
| **Strategy** | `DusmanDavranisi`, `AgresifDavranis`, `TemkinliDavranis` | Düşmanın ne yapacağına davranış nesnesi karar veriyor. Ejderha oyun sırasında davranışını değiştiriyor; bunu kalıtımla yapmak mümkün olmazdı. |
| **Observer** | `OlayYayinci`, `OyunDinleyici`, `Istatistik`, `ZindanbazPenceresi`, `KonsolArayuz` | Oyun "şu oldu" diye haber veriyor, istatistik ve arayüzler bunu dinliyor. Oyun kimin dinlediğini bilmiyor. Bu sayede aynı oyun hem pencerede hem terminalde çalışıyor. |
| **State** | `OyunDurumu`, `KesifDurumu`, `SavasDurumu`, `OyunBittiDurumu` | Hangi işlemlerin yapılabileceğine o anki durum karar veriyor. Savaşta ilerlenemiyor, keşifte saldırılamıyor. Penceredeki düğmeler de buna göre açılıp kapanıyor. |
| **Iterator** | `Zindan.__iter__` | Odalar listesi dışarıya açılmadan `for oda in zindan` ile dolaşılabiliyor. |
| **Template Method** (küçük) | `Kahraman.ozel_yetenek()` | "Bu savaşta kullanıldı mı?" kontrolü üst sınıfta bir kere yazıldı; alt sınıflar sadece yeteneğin ne yaptığını (`_yetenegi_uygula`) yazıyor. |

**MVC:** Oyun mantığı (`model/`, `oyun/`) arayüzden (`arayuz/`) tamamen ayrı. `Oyun` sınıfı ekrana hiçbir şey yazmıyor ve kullanıcıdan hiçbir şey okumuyor.

## SOLID

- **S (Tek sorumluluk):** Savaş kuralları `Oyun`'da, istatistik `Istatistik`'te, mesaj metinleri `mesajlar.py`'de, ekran `pencere.py`'de.
- **O (Açık/kapalı):** Yeni düşman, davranış, iksir ya da arayüz eklemek için mevcut savaş kodu değişmiyor.
- **L (Liskov):** Her `Dusman` alt sınıfı, `Dusman` beklenen her yerde sorunsuz kullanılabiliyor. Savaş kodu hangi düşmanla savaştığını bilmiyor.
- **I (Arayüz ayrımı):** Arayüzler küçük: `Kullanilabilir` tek metot, `DusmanDavranisi` tek metot, `OyunDinleyici` tek metot.
- **D (Bağımlılığın tersine çevrilmesi):** `Dusman` somut davranışlara değil `DusmanDavranisi` arayüzüne, `OlayYayinci` somut dinleyicilere değil `OyunDinleyici` arayüzüne bağımlı.

## Dokümanlar ve diyagramlar

- [Yazılım Gereksinim Dokümanı (SRS)](docs/SRS.md)
- [Sınıf diyagramı 1: Karakterler, eşyalar, davranışlar, fabrikalar](docs/uml/1_sinif_diyagrami_model.png)
- [Sınıf diyagramı 2: Oyun motoru, State, Observer, arayüzler](docs/uml/2_sinif_diyagrami_oyun.png)
- [Use Case diyagramı](docs/uml/3_use_case_diyagrami.png)
- [Sequence diyagramı: "Saldır" düğmesine basılınca](docs/uml/4_sequence_saldir.png)
- [State diyagramları: Oyun durumları ve Ejderha'nın davranışı](docs/uml/5_state_diyagrami.png)
- [Activity diyagramı: Bir oyunun akışı](docs/uml/6_activity_diyagrami.png)

Diyagramlar Mermaid (`.mmd`) ve Graphviz (`.dot`) ile kod olarak yazıldı; kaynak dosyaları da `docs/uml` klasöründe.

## Yapay zekâ kullanımı

Bu projede, ders sorumlusunun izniyle, fikir geliştirme, kavramların açıklanması ve kodun adım adım birlikte yazılması aşamalarında yapay zekâ desteği (Claude) kullanıldı.
