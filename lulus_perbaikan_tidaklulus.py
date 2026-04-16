nilai = int(input("Masukkan nilai :"))
absensi = int(input("Masukkan nilai :"))

if nilai > 70 and absensi > 50:
    print("lulus")
elif nilai < 70 and absensi > 70 or nilai > 70 and absensi < 50:
    print("boleh perbaikan")
else:
    print("tidak lulus dan tidak bisa melakukan perbaikan")