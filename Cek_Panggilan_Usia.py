umur_kat = int(input("masukkan usia :"))

if umur_kat >= 1 and umur_kat <= 5:
    print("Balita")
elif umur_kat >= 6 and umur_kat <= 12:
    print("Anak-anak")
elif umur_kat >12  and umur_kat <= 17:
    print("Remaja")
elif umur_kat >17:
    print("Dewasa")
