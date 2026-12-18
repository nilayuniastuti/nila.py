# Kasir & Pemecah Kembalian Cerdas - Toko Nila Berkah
# Hanya pakai Topik A-G: input, variabel, casting, operator, print

print("===== TOKO LOTU CITY =====")
print("Kasir & Pemecah Kembalian Cerdas")
print("=============================")

# INPUT
nama_barang1 = input("Nama Barang 1: ")
harga1 = int(input("Harga Barang 1: "))
jumlah1 = int(input("Jumlah Barang 1: "))

nama_barang2 = input("Nama Barang 2: ")
harga2 = int(input("Harga Barang 2: "))
jumlah2 = int(input("Jumlah Barang 2: "))

uang_bayar = int(input("Uang Bayar: "))

# PROSES - Hitung Total
subtotal1 = harga1 * jumlah1
subtotal2 = harga2 * jumlah2
total = subtotal1 + subtotal2
kembalian = uang_bayar - total
is_cukup = uang_bayar >= total
kurang_bayar = total - uang_bayar

# PROSES - Pecah Kembalian pakai // dan %
lembar_50000 = kembalian // 50000
sisa = kembalian % 50000

lembar_20000 = sisa // 20000
sisa = sisa % 20000

lembar_10000 = sisa // 10000
sisa = sisa % 10000

lembar_5000 = sisa // 5000
sisa = sisa % 5000

lembar_2000 = sisa // 2000
sisa = sisa % 2000

lembar_1000 = sisa // 1000
sisa = sisa % 1000

koin_500 = sisa // 500
sisa = sisa % 500

koin_200 = sisa // 200
sisa = sisa % 200

koin_100 = sisa // 100
sisa = sisa % 100

# OUTPUT - Struk
print("\n===== STRUK BELANJA =====")
print(f"{nama_barang1} x {jumlah1} = Rp {subtotal1}")
print(f"{nama_barang2} x {jumlah2} = Rp {subtotal2}")
print(f"Total Belanja : Rp {total}")
print(f"Uang Bayar     : Rp {uang_bayar}")
print(f"Kembalian      : Rp {kembalian}")
print(f"Pembayaran Cukup (True/False) : {is_cukup}")
print(f"Kekurangan Bayar : Rp {kurang_bayar}")
print("\n--- Rincian Kembalian ---")
print(f"Rp 50000 : {lembar_50000} lembar")
print(f"Rp 20000 : {lembar_20000} lembar")
print(f"Rp 10000 : {lembar_10000} lembar")
print(f"Rp 5000  : {lembar_5000} lembar")
print(f"Rp 2000  : {lembar_2000} lembar")
print(f"Rp 1000  : {lembar_1000} lembar")
print(f"Rp 500   : {koin_500} koin")
print(f"Rp 200   : {koin_200} koin")
print(f"Rp 100   : {koin_100} koin")
print(f"Sisa Akhir: Rp {sisa}")
print("Terima kasih sudah belanja di Toko Nila Berkah!")