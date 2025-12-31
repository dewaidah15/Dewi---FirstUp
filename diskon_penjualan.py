print("=== Menghitung Diskon ====")

kdpel = input("Masukkan Kode Pelanggan : ")
nmpel = input("Masukkan nama lengkap : ")
nmbrg = input("Masukkan nama barang : ")

try:
    jmbeli = int(input("Masukkan jumlah yang dibeli : "))
except:
    print("Jumlah harus berupa angka bulat")
    exit()

if nmbrg == "buku":
    hrgbrg = 25000
elif nmbrg == "pulpen":
    hrgbrg = 15000
elif nmbrg == "pensil":
    hrgbrg = 10000
else:
    print("Barang tidak tersedia")
    exit()

jumlah_bayar = hrgbrg * jmbeli

if jumlah_bayar > 50000:
    diskon = jumlah_bayar * 0.05
    print("Anda mendapatkan diskon")
else:
    diskon = 0

total_bayar = jumlah_baya - diskon

print("\n=== Data Penjualan ===")
print("Kode Pelanggan : ", kdpel)
print("Nama Pelanggan : ", nmpel)
print("Nama barang    : ", nmbrg)
print("Harga barang   : ", hrgbrg)
print("Jumlah dibeli  : ", jmbeli)
print("Jumlah  bayar  : ", jumlah_bayar)
print("Diskon         : ", diskon)
print("Total Bayar    : ", total_bayar)