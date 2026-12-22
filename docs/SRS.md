# Zindanbaz - Yazılım Gereksinim Dokümanı (SRS)

**Ders:** YBS203 Nesneye Yönelik Programlama\
**Hazırlayan:** Tuanna YILDIZ (030425052)\
**Sürüm:** 1.1\
**Tarih:** 22.12.2026

## 1. Giriş

### 1.1 Amaç
Bu dokümanda Zindanbaz oyununun neler yapacağını anlatıyorum. Zindanbaz, bilgisayarda oynanan metin tabanlı bir zindan macerası oyunu. Doküman hem projeyi değerlendirecek hocamız hem de kodu yazarken bana yol göstermesi için hazırlandı. Yazılımın nasıl tasarlandığı (sınıflar, tasarım kalıpları) `docs/uml` klasöründeki diyagramlarda gösteriliyor.

### 1.2 Kapsam
Oyunda oyuncu önce bir kahraman yaratıyor, sonra beş odalı bir zindanda sırayla ilerliyor. Odalarda düşmanlarla savaşıyor, sandıklardan iksir topluyor ve son odadaki Ejderha'yı yenerse oyunu kazanıyor.

Oyunda olacaklar:
- Savaşçı ve Büyücü olmak üzere iki kahraman sınıfı
- Goblin, İskelet, Ork ve son boss olarak Ejderha
- Her düşmanın kendine göre bir davranışı (her tur saldıran ya da canı azalınca savunan)
- Sırayla ilerlenen beş oda
- Sıra tabanlı savaş (saldır, özel yetenek, iksir iç, kaç)
- Can İksiri ve Güç İksiri
- Deneyim puanı ve seviye atlama
- Oyun sonunda istatistik ekranı
- Pencereli bir arayüz, ayrıca istenirse terminalden oynama seçeneği

Proje süresi kısıtlı olduğu için şunları bu sürüme almadım: harita üzerinde yön seçme, oyunu kaydetme, dükkan ve para sistemi.

### 1.3 Terimler
- **Can:** Karakterin kalan dayanıklılığı. Sıfır olunca karakter yenilir.
- **Saldırı gücü:** Karakterin bir vuruşta verdiği temel hasar.
- **Deneyim:** Düşman yenince kazanılan puan. Belli bir puana ulaşınca kahraman seviye atlar.
- **Boss:** Son odadaki en güçlü düşman (Ejderha).
- **Sıra tabanlı savaş:** Kahramanla düşmanın sırayla hamle yaptığı savaş.
- **Davranış:** Bir düşmanın kendi sırasında ne yapacağını belirleyen kural (Agresif, Temkinli).
- **Savaş günlüğü:** Oyunda olan her şeyin sırayla yazıldığı metin alanı.

## 2. Genel Bakış

Zindanbaz tek başına çalışan bir masaüstü uygulaması. İnternet bağlantısı veya veritabanı gerektirmiyor. Oyun açıldığında bir pencere geliyor ve oyuncu her şeyi düğmelerle yapıyor. İsteyen `python main.py --konsol` komutuyla aynı oyunu terminalde de oynayabiliyor.

Oyunun tek kullanıcısı oyuncu. Oyuncunun programlama bilmesine gerek yok.

Çalışması için Python 3.10 veya üstü yeterli. Pencere için kullanılan tkinter Python ile birlikte geldiği için ek bir kütüphane kurmak gerekmiyor. Windows, macOS ve Linux'ta çalışıyor.

Oyun ilerlemesi sadece oyun açıkken tutuluyor, program kapanınca kaybediliyor. Bu bilinçli bir karar, kaydetme özelliği ileriki bir sürüme bırakıldı.

## 3. Fonksiyonel Gereksinimler

### Kahraman oluşturma
1. Oyun başında oyuncudan kahramanının adı istenmeli.
2. Ad 2 ile 15 karakter arasında olmalı. Uymazsa oyuncu uyarılıp ad tekrar istenmeli.
3. Oyuncu Savaşçı veya Büyücü sınıfını seçebilmeli. Seçim ekranında her sınıfın kısa açıklaması görünmeli.
4. Kahraman, seçilen sınıfın başlangıç değerleriyle ve çantasında 1 Can İksiri ile oyuna başlamalı.

### Zindanda ilerleme
5. Zindan sırayla geçilen beş odadan oluşmalı.
6. Yeni bir odaya girilince oda numarası ve odada ne olduğu gösterilmeli.
7. Sandık olan odada sandıktaki iksirler kahramanın çantasına eklenmeli.
8. Oda temizlenince oyuncu sonraki odaya geçebilmeli. Kahramanın durumu ve çantası her an görülebilmeli.

### Savaş
9. Düşman olan bir odada savaş başlamalı. Oyuncu her turda saldır, özel yetenek, iksir iç veya kaç seçeneklerinden birini seçebilmeli.
10. Her turun sonunda kahramanın ve düşmanın kalan canı gösterilmeli.
11. Kahraman hamlesini yaptıktan sonra düşman kendi davranışına göre hamle yapmalı (saldırmalı ya da savunmaya geçmeli).
12. Özel yetenek her savaşta sadece bir kere kullanılabilmeli.
13. Kaçma denemesi yarı yarıya şansla başarılı olmalı. Başarılı olursa kahraman deneyim kazanmadan yoluna devam etmeli, başarısız olursa sıra düşmana geçmeli.
14. Ejderha'dan kaçılamamalı.
15. Düşmanın canı sıfıra inince savaş kazanılmalı ve kahraman o düşmanın deneyim puanını almalı.
16. Ejderha'nın canı yarıya inince öfkelenmeli ve davranışı değişmeli. Oyuncuya bu haber verilmeli.

### Çanta ve iksirler
17. Oyuncu çantasındaki iksirleri ve kaç tane olduklarını görebilmeli.
18. Can İksiri kahramanın canını 40 artırmalı ama can, maksimum değerini geçmemeli.
19. Güç İksiri kahramanın saldırı gücünü o savaşın sonuna kadar 5 artırmalı.
20. Çantada iksir yokken iksir içilmeye çalışılırsa oyuncu uyarılmalı ve turu boşa gitmemeli.

### Deneyim ve seviye
21. Kahramanın deneyimi yeterli puana ulaşınca seviyesi bir artmalı.
22. Seviye atlayınca kahramanın maksimum canı ve saldırı gücü artmalı, canı tamamen dolmalı.

### Oyunun bitişi
23. Kahramanın canı sıfıra inerse oyun kaybedilmiş olarak bitmeli.
24. Ejderha yenilirse oyun kazanılmış olarak bitmeli.
25. Oyun sonunda yenilen düşman sayısı, kaçılan savaş sayısı, verilen ve alınan toplam hasar, içilen iksir sayısı ve ulaşılan seviye gösterilmeli.
26. Oyuncu oyun sonunda yeniden oynamayı veya çıkmayı seçebilmeli.

### Hatalı işlemler
27. Oyuncu o an yapılamayacak bir şey denerse (menüde olmayan seçenek, boş çantadan iksir, ikinci kez özel yetenek, Ejderha'dan kaçma) program kapanmamalı, oyuncu anlaşılır bir mesajla uyarılmalı.

### Arayüz
28. Pencerede kahramanın ve düşmanın can barları, seviyesi, gücü ve çantası görünmeli. Can azaldıkça barın rengi yeşilden sarıya, sonra kırmızıya dönmeli.
29. Oyunda olan her şey savaş günlüğüne türüne göre farklı renklerle yazılmalı.
30. O an yapılamayacak işlemlerin düğmeleri kapalı olmalı (örneğin savaşta "Sonraki Oda", keşifte "Saldır" düğmesi).
31. Aynı oyun terminalden de oynanabilmeli.

## 4. Diğer Gereksinimler

- **Kullanım kolaylığı:** Oyuncu sadece düğmelere basarak oynayabilmeli. Kullanılamayan düğmeler kapalı görünmeli.
- **Çökmeme:** Oyuncu ne yaparsa yapsın program hata verip kapanmamalı. Hatalar yakalanıp anlaşılır bir mesajla gösterilmeli.
- **Kolay geliştirilebilirlik:** Oyuna yeni bir düşman, yeni bir düşman davranışı, yeni bir iksir veya yeni bir arayüz eklemek için savaş kodunu değiştirmek gerekmemeli. Bunu sağlamak için tasarımda Factory, Strategy, Observer ve State kalıplarını kullandım.
- **Oyun mantığının arayüzden ayrı olması:** Oyunun kuralları ekrana yazı yazan veya düğme gösteren koddan tamamen ayrı olmalı. Böylece aynı oyun hem pencerede hem terminalde çalışabiliyor.
- **Test edilebilirlik:** Canın sıfırın altına düşmemesi gibi temel kurallar ve tasarım kalıplarının doğru çalışması birim testleriyle kontrol edilebilmeli. Projede 32 birim testi var.
- **Denge:** İki kahraman sınıfıyla da oyunu kazanmak mümkün ama zor olmalı.

## 5. Kullanım Senaryoları

Oyuncunun oyunda yapabildikleri (Use Case diyagramı: `docs/uml/3_use_case_diyagrami.png`):
- Kahraman oluşturmak
- Sonraki odaya ilerlemek (odada sandık varsa sandık açılır, düşman varsa savaş başlar)
- Savaş hamlesi yapmak: saldırmak, özel yetenek kullanmak, iksir içmek veya kaçmak
- Çantasına ve durumuna bakmak
- Oyun sonunda sonuçları görmek

### Savaş senaryosu
Oyunun en karmaşık kısmı savaş olduğu için onu adım adım yazdım. Bu senaryonun sınıflar arasındaki akışı `docs/uml/4_sequence_saldir.png` diyagramında gösteriliyor.

Normal akış:
1. Oyuncu düşman olan bir odaya girer, ekranda düşman, davranışı ve canlar görünür.
2. Oyuncuya savaş düğmeleri açılır, "Sonraki Oda" düğmesi kapanır.
3. Oyuncu saldırmayı seçer ve düşmana hasar verir.
4. Düşman hâlâ ayaktaysa kendi davranışına göre saldırır ya da savunmaya geçer.
5. Can barları güncellenir.
6. Taraflardan biri yenilene kadar 3-5. adımlar tekrar eder.
7. Düşman yenilirse kahraman deneyim kazanır, gerekirse seviye atlar ve "Sonraki Oda" düğmesi tekrar açılır.

Farklı durumlar:
- Oyuncu özel yeteneği seçerse ve bu savaşta henüz kullanmadıysa yetenek çalışır. Kullandıysa uyarı verilir, tur harcanmaz.
- Oyuncu iksir içmek isterse ama çantası boşsa uyarı verilir, tur harcanmaz.
- Oyuncu Ejderha'dan kaçmaya çalışırsa kaçamayacağı söylenir, tur harcanmaz.
- Ejderha'nın canı yarıya inerse öfkelenir ve her tur saldırmaya başlar.
- Kahramanın canı sıfıra inerse oyun biter.

## 6. İleride Eklenebilecekler
- Yön seçilebilen harita ve birden fazla kat
- Oyunu kaydetme ve kaldığı yerden devam etme
- Altın, dükkan, silah ve zırh
- Okçu gibi yeni kahraman sınıfları
- En yüksek skor tablosu
- Ses efektleri ve karakter görselleri

## 7. Oyun Kuralları

**Kahramanlar**

| Sınıf | Can | Saldırı Gücü | Özel Yetenek |
|---|---|---|---|
| Savaşçı | 110 | 12 | Güçlü Darbe: saldırı gücünün 2 katı hasar verir |
| Büyücü | 100 | 12 | Ateş Topu: 35 hasar verir, hiç ıskalamaz |

**Düşmanlar**

| Düşman | Can | Saldırı Gücü | Deneyim | Davranışı |
|---|---|---|---|---|
| Goblin | 30 | 6 | 20 | Agresif: her tur saldırır |
| İskelet | 40 | 8 | 30 | Temkinli: canı %30'un altına düşünce bazen savunmaya geçer, sonraki hasarı yarıya indirir |
| Ork | 60 | 11 | 45 | Agresif: her tur saldırır |
| Ejderha | 145 | 16 | 100 | Önce temkinli, canı yarıya inince öfkelenip agresif olur |

**Odalar:** 1. oda Goblin, 2. oda sandık (1 Can İksiri, 1 Güç İksiri), 3. oda İskelet, 4. oda Ork, 5. oda Ejderha.

**Diğer kurallar**
- Bir vuruşun hasarı, saldırı gücüne 0 ile 4 arası rastgele bir sayı eklenerek bulunur.
- Normal saldırılar %10 ihtimalle ıskalar. Özel yetenekler ıskalamaz.
- Bir sonraki seviyeye geçmek için gereken toplam deneyim, mevcut seviyenin 50 katıdır (2. seviye için 50, 3. seviye için 100).
- Seviye atlayınca maksimum can 15, saldırı gücü 3 artar.

Değerler, oyunu her sınıfla yüzlerce kez otomatik oynatan bir simülasyonla (`denge_simulasyonu.py`) dengelendi. Mantıklı oynayan bir oyuncu iki sınıfla da yaklaşık %70-75 oranında kazanıyor.
