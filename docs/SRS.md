# Zindanbaz - Yazılım Gereksinim Dokümanı (SRS)

**Ders:** YBS203 Nesneye Yönelik Programlama
**Hazırlayan:** Tuanna YILDIZ (030425052)
**Tarih:** 15.12.2026

## 1. Giriş

### 1.1 Amaç
Bu dokümanda Zindanbaz oyununun neler yapacağını anlatıyorum. Zindanbaz, terminalde oynanan metin tabanlı bir zindan macerası oyunu. Doküman hem projeyi değerlendirecek hocamız hem de kodu yazarken bana yol göstermesi için hazırlandı.

### 1.2 Kapsam
Oyunda oyuncu önce bir kahraman yaratıyor, sonra beş odalı bir zindanda sırayla ilerliyor. Odalarda düşmanlarla savaşıyor, sandıklardan iksir topluyor ve son odadaki Ejderha'yı yenerse oyunu kazanıyor.

Oyunda olacaklar:
- Savaşçı ve Büyücü olmak üzere iki kahraman sınıfı
- Goblin, İskelet, Ork ve son boss olarak Ejderha
- Sırayla ilerlenen beş oda
- Sıra tabanlı savaş (saldır, özel yetenek, iksir iç, kaç)
- Can İksiri ve Güç İksiri
- Deneyim puanı ve seviye atlama
- Oyun sonunda istatistik ekranı

Proje süresi kısıtlı olduğu için şunları bu sürüme almadım: harita üzerinde yön seçme, oyunu kaydetme, dükkan ve para sistemi, grafik arayüz.

### 1.3 Terimler
- **Can:** Karakterin kalan dayanıklılığı. Sıfır olunca karakter yenilir.
- **Saldırı gücü:** Karakterin bir vuruşta verdiği temel hasar.
- **Deneyim:** Düşman yenince kazanılan puan. Belli bir puana ulaşınca kahraman seviye atlar.
- **Boss:** Son odadaki en güçlü düşman (Ejderha).
- **Sıra tabanlı savaş:** Kahramanla düşmanın sırayla hamle yaptığı savaş.

## 2. Genel Bakış

Zindanbaz tek başına çalışan bir konsol uygulaması. İnternet bağlantısı veya veritabanı gerektirmiyor. Oyuncu her şeyi ekrandaki menülerden numara girerek yapıyor.

Oyunun tek kullanıcısı oyuncu. Oyuncunun programlama bilmesine gerek yok, menüleri okuyup numara girebilmesi yeterli.

Çalışması için Python 3.10 veya üstü yeterli, ek bir kütüphane kurmak gerekmiyor. Windows, macOS ve Linux'ta çalışıyor.

Oyun ilerlemesi sadece oyun açıkken tutuluyor, program kapanınca kaybediliyor. Bu bilinçli bir karar, kaydetme özelliği ileriki bir sürüme bırakıldı.

## 3. Fonksiyonel Gereksinimler

### Kahraman oluşturma
1. Oyun başında oyuncudan kahramanının adı istenmeli.
2. Ad 2 ile 15 karakter arasında olmalı. Uymazsa oyuncu uyarılıp ad tekrar istenmeli.
3. Oyuncu Savaşçı veya Büyücü sınıfını seçebilmeli.
4. Kahraman, seçilen sınıfın başlangıç değerleriyle ve çantasında 1 Can İksiri ile oyuna başlamalı.

### Zindanda ilerleme
5. Zindan sırayla geçilen beş odadan oluşmalı.
6. Yeni bir odaya girilince oda numarası ve odada ne olduğu ekrana yazılmalı.
7. Sandık olan odada sandıktaki iksirler kahramanın çantasına eklenmeli.
8. Oda temizlenince oyuncu sonraki odaya geçmeyi veya çantasına bakmayı seçebilmeli.

### Savaş
9. Düşman olan bir odada savaş başlamalı. Oyuncu her turda saldır, özel yetenek, iksir iç veya kaç seçeneklerinden birini seçebilmeli.
10. Her turun sonunda kahramanın ve düşmanın kalan canı gösterilmeli.
11. Kahraman hamlesini yaptıktan sonra düşman kendi davranışına göre hamle yapmalı.
12. Özel yetenek her savaşta sadece bir kere kullanılabilmeli.
13. Kaçma denemesi yarı yarıya şansla başarılı olmalı. Başarılı olursa kahraman deneyim kazanmadan sonraki odaya geçmeli, başarısız olursa sıra düşmana geçmeli.
14. Ejderha'dan kaçılamamalı.
15. Düşmanın canı sıfıra inince savaş kazanılmalı ve kahraman o düşmanın deneyim puanını almalı.

### Çanta ve iksirler
16. Oyuncu çantasındaki iksirleri ve kaç tane olduklarını görebilmeli.
17. Can İksiri kahramanın canını 40 artırmalı ama can, maksimum değerini geçmemeli.
18. Güç İksiri kahramanın saldırı gücünü o savaşın sonuna kadar 5 artırmalı.
19. Çantada olmayan bir iksir içilmeye çalışılırsa oyuncu uyarılmalı ve turu boşa gitmemeli.

### Deneyim ve seviye
20. Kahramanın deneyimi yeterli puana ulaşınca seviyesi bir artmalı.
21. Seviye atlayınca kahramanın maksimum canı ve saldırı gücü artmalı, canı tamamen dolmalı.

### Oyunun bitişi
22. Kahramanın canı sıfıra inerse oyun kaybedilmiş olarak bitmeli.
23. Ejderha yenilirse oyun kazanılmış olarak bitmeli.
24. Oyun sonunda yenilen düşman sayısı, verilen ve alınan toplam hasar, içilen iksir sayısı ve ulaşılan seviye gösterilmeli.
25. Oyuncu oyun sonunda tekrar oynamayı veya çıkmayı seçebilmeli.

### Hatalı giriş
26. Menüde olmayan bir seçenek veya sayı olmayan bir şey yazılırsa program kapanmamalı, oyuncu uyarılıp seçim tekrar istenmeli.

## 4. Diğer Gereksinimler

- **Kullanım kolaylığı:** Her ekranda oyuncunun hangi numaraları girebileceği açıkça yazmalı.
- **Çökmeme:** Oyuncu ne yazarsa yazsın program hata verip kapanmamalı. Hatalar yakalanıp anlaşılır bir mesajla gösterilmeli.
- **Kolay geliştirilebilirlik:** Oyuna yeni bir düşman, yeni bir düşman davranışı veya yeni bir iksir eklemek için savaş kodunu değiştirmek gerekmemeli. Bunu sağlamak için tasarımda Factory, Strategy ve Observer kalıplarını kullanacağım.
- **Test edilebilirlik:** Canın sıfırın altına düşmemesi gibi temel kurallar birim testleriyle kontrol edilebilmeli.

## 5. Kullanım Senaryoları

Oyuncunun oyunda yapabildikleri:
- Kahraman oluşturmak
- Sonraki odaya geçmek
- Düşmanla savaşmak
- İksir içmek
- Çantasına bakmak
- Oyun sonunda sonuçları görmek

### Savaş senaryosu
Oyunun en karmaşık kısmı savaş olduğu için onu adım adım yazdım.

Normal akış:
1. Oyuncu düşman olan bir odaya girer, ekranda düşman ve canlar görünür.
2. Oyuncuya savaş menüsü gösterilir.
3. Oyuncu saldırmayı seçer ve düşmana hasar verir.
4. Düşman hâlâ ayaktaysa o da kendi davranışına göre hamle yapar.
5. Kalan canlar gösterilir.
6. Taraflardan biri yenilene kadar 2-5. adımlar tekrar eder.
7. Düşman yenilirse kahraman deneyim kazanır, gerekirse seviye atlar.

Farklı durumlar:
- Oyuncu özel yeteneği seçerse ve bu savaşta henüz kullanmadıysa yetenek çalışır. Kullandıysa uyarı verilir ve menüye dönülür.
- Oyuncu iksir içmek isterse ama çantası boşsa uyarı verilir, tur harcanmaz.
- Oyuncu Ejderha'dan kaçmaya çalışırsa kaçamayacağı söylenir ve menüye dönülür.
- Kahramanın canı sıfıra inerse oyun biter.

## 6. İleride Eklenebilecekler
- Yön seçilebilen harita ve birden fazla kat
- Oyunu kaydetme ve kaldığı yerden devam etme
- Altın, dükkan, silah ve zırh
- Okçu gibi yeni kahraman sınıfları
- En yüksek skor tablosu

## 7. Oyun Kuralları

Bu değerler başlangıç için belirlendi, oyunu test ederken çok kolay veya çok zor gelirse değiştirilebilir.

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

Değerler, oyunu her sınıfla yüzlerce kez otomatik oynatan bir simülasyonla dengelendi; iki sınıfın da kazanma oranı %75 civarında.

**Odalar:** 1. oda Goblin, 2. oda sandık (1 Can İksiri, 1 Güç İksiri), 3. oda İskelet, 4. oda Ork, 5. oda Ejderha.

**Diğer kurallar**
- Bir vuruşun hasarı, saldırı gücüne 0 ile 4 arası rastgele bir sayı eklenerek bulunur.
- Normal saldırılar %10 ihtimalle ıskalar.
- Bir sonraki seviyeye geçmek için gereken toplam deneyim, mevcut seviyenin 50 katıdır (2. seviye için 50, 3. seviye için 100).
- Seviye atlayınca maksimum can 15, saldırı gücü 3 artar.