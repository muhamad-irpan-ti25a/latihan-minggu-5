kwh = int(input("Masukkan jumlah KWH: "))

if kwh <= 100:
    total = kwh * 500

elif kwh <= 300:
    pengerjaan1 = (100 * 500)
    pengerjaan2 = ((kwh - 100) * 1000)
    hasil = pengerjaan1, pengerjaan2
    total = pengerjaan1 + pengerjaan2
    print("hasilnya adalah = ", (hasil))
    print("Total biaya listrik: Rp", total)

elif kwh <= 1000:
    pengerjaan1 = (100 * 500)
    pengerjaan2 = (200 * 1000)
    pengerjaan3 = ((kwh - 300) * 2000)
    hasil = pengerjaan1, pengerjaan2, pengerjaan3
    total = pengerjaan1 + pengerjaan2 + pengerjaan3
    print("hasilnya adalah = ", hasil)
    print("Total biaya listrik: Rp", total) 

