print("Su Tüketimi Hesaplayıcı")
print("-" * 25)

litre = float(input("Günde kaç litre su kullanıyorsunuz? "))
kisi = int(input("Kaç kişi kullanıyor? "))

kisi_basi = litre / kisi

print(f"\nKişi başı: {kisi_basi:.0f} litre")

if kisi_basi <= 100:
    print("Çok iyi! Su kullanımınız verimli.")
elif kisi_basi <= 150:
    print("Normal seviyedesiniz.")
elif kisi_basi <= 200:
    print("Yüksek! Ortalamanın üstünde su harcıyorsunuz.")
else:
    print("Çok yüksek! Su israfı yapıyorsunuz, tasarruf edin.")

print("(Referans: kişi başı günlük ~150 litre ortalama)")