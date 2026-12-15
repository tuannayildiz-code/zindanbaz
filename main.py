from model.kahraman import Savasci, Buyucu

# Düşmanları henüz yazmadık, o yüzden şimdilik iki kahramanı deniyoruz.
savasci = Savasci("Tuanna")
buyucu = Buyucu("Merlin")

print("--- Başlangıç ---")
print(savasci)
print(buyucu)

print("\n--- Savaşçı saldırıyor ---")
hasar = savasci.saldir(buyucu)
print(f"{savasci.ad}, {buyucu.ad}'e {hasar} hasar verdi.")
print(buyucu)

print("\n--- Büyücü özel yeteneğini kullanıyor ---")
hasar = buyucu.ozel_yetenek(savasci)
print(f"{buyucu.YETENEK_ADI}! {savasci.ad} {hasar} hasar aldı.")
print(savasci)

print("\n--- Aynı savaşta yeteneği tekrar denesin ---")
sonuc = buyucu.ozel_yetenek(savasci)
if sonuc is None:
    print("Özel yetenek bu savaşta zaten kullanıldı!")

print("\n--- Savaşçı 60 deneyim kazanıyor ---")
if savasci.deneyim_kazan(60):
    print("Seviye atladın!")
print(savasci)