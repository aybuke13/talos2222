def ortalama_hesapla(n1, n2, n3):
    """Üç sınav notunun ortalamasını hesaplar."""
    return (n1 + n2 + n3) / 3


def sonuc_yazdir(ortalama):
    """Ortalama değerine göre geçip kaldığını ekrana yazar."""
    if ortalama >= 50:
        print("Durum: Geçtiniz ")
    else:
        print("Durum: Kaldınız ")


def main():
    print("📘 Not Ortalaması Hesaplama Programı\n")

    # Kullanıcıdan giriş al
    n1 = float(input("1. notu giriniz: "))
    n2 = float(input("2. notu giriniz: "))
    n3 = float(input("3. notu giriniz: "))

    # Ortalama hesapla
    ortalama = ortalama_hesapla(n1, n2, n3)

    # Sonuç yazdır
    sonuc_yazdir(ortalama)

    print(f"Hesaplanan Ortalama: {ortalama:.2f}")


# Programı çalıştır
if __name__ == "__main__":
    main()
