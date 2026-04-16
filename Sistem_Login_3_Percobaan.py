kesempatan = 3

while kesempatan > 0:
    username = input("masukkan username: ")
    password = input("asukkan password: ")
    
    if username == "fathanganteng" and password == "fathanganteng123":
        print("Login berhasil")
        break
    else:
        kesempatan -= 1
        print("login gagal, percobaan tersisa:", kesempatan)

if kesempatan == 0:
    print("akun terkunci")