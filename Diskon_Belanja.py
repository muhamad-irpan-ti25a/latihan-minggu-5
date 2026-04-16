total_belanja = int(input("masukkan total belanja :"))

if total_belanja >= 100000:
    diskon = total_belanja * (10/100)
    total_setelah_diskon = total_belanja - diskon
    total = total_setelah_diskon
else:
    diskon = 0
    total = total_belanja - diskon

print("total belanja = ", total)
