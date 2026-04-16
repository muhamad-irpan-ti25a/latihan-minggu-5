kerja = int(input("masukkan berapa lama bekerja :"))
performa = input("masukkan performa (baik/tidak) :")

if kerja >= 5 and performa == "baik":
    print("bonus besar")
elif kerja >=5 or performa == "baik":
    print("bonus kecil")
else:
    print("tanpa bonus")
