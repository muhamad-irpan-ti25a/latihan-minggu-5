belanja = int(input("masukkan total belanja :"))

if belanja >= 500000:
    diskon = 0.20
elif belanja >= 300000:
    diskon = 0.10
elif belanja >= 100000:
    diskon = 0.05
else:
    diskon = 0

potongan = belanja * diskon
total = belanja - potongan

print("potongan = Rp.", potongan)
print("total harga bayar = Rp.", total)