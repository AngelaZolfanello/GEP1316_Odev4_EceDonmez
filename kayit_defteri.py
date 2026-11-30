
# Asset ve Gorev Kayit Defteri

kayitlar = [
    {
        "ad": "Wooden Chair",
        "tur": "Prop",
        "sorumlu": "Ece",
        "durum": "Tamamlandi",
        "oncelik": "Yuksek"
    },
    {
        "ad": "Main Character",
        "tur": "Character",
        "sorumlu": "Ali",
        "durum": "Devam Ediyor",
        "oncelik": "Orta"
    }
]

# Yeni kayit ekleme fonksiyonu
def kayit_ekle():
    ad = input("Asset adi: ")
    tur = input("Asset turu: ")
    sorumlu = input("Sorumlu kisi: ")
    durum = input("Durum: ")
    oncelik = input("Oncelik: ")

    yeni_kayit = {
        "ad": ad,
        "tur": tur,
        "sorumlu": sorumlu,
        "durum": durum,
        "oncelik": oncelik
    }

    kayitlar.append(yeni_kayit)
    print("Kayit basariyla eklendi!")

# Kayitlari listeleme fonksiyonu
def kayitlari_listele():
    if len(kayitlar) == 0:
        print("Kayit bulunamadi.")
    else:
        for kayit in kayitlar:
            print("--------------------")
            print("Asset Adi:", kayit["ad"])
            print("Tur:", kayit["tur"])
            print("Sorumlu:", kayit["sorumlu"])
            print("Durum:", kayit["durum"])
            print("Oncelik:", kayit["oncelik"])

# Duruma gore kayit arama fonksiyonu
def kayit_ara(durum):
    bulunanlar = []

    for kayit in kayitlar:
        if kayit["durum"].lower() == durum.lower():
            bulunanlar.append(kayit)

    return bulunanlar


# Kayitlarin ozetini hesaplama fonksiyonu
def kayit_ozeti():
    toplam = len(kayitlar)
    tamamlanan = 0
    devam_eden = 0
    bekleyen = 0

    for kayit in kayitlar:
        if kayit["durum"].lower() == "tamamlandi":
            tamamlanan += 1
        elif kayit["durum"].lower() == "devam ediyor":
            devam_eden += 1
        elif kayit["durum"].lower() == "bekliyor":
            bekleyen += 1

    print("Toplam kayit:", toplam)
    print("Tamamlanan:", tamamlanan)
    print("Devam eden:", devam_eden)
    print("Bekleyen:", bekleyen)


# Ana menu
def menu():
    while True:
        print("\n=== ASSET VE GOREV KAYIT DEFTERI ===")
        print("1. Yeni kayit ekle")
        print("2. Tum kayitlari listele")
        print("3. Duruma gore kayit ara")
        print("4. Kayit ozetini gor")
        print("5. Cikis")

        secim = input("Seciminiz: ")

        if secim == "1":
            kayit_ekle()

        elif secim == "2":
            kayitlari_listele()

        elif secim == "3":
            aranan_durum = input("Aranacak durum: ")
            sonuclar = kayit_ara(aranan_durum)

            if len(sonuclar) == 0:
                print("Uygun kayit bulunamadi.")
            else:
                for kayit in sonuclar:
                    print(kayit)

        elif secim == "4":
            kayit_ozeti()

        elif secim == "5":
            print("Programdan cikiliyor...")
            break

        else:
            print("Gecersiz secim! Tekrar deneyin.")


# Programi baslat
menu()
