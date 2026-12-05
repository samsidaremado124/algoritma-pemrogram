# Parameter pribadi dari NPM (26610004)
x = 4
z = 4

total_belanja = 0
jumlah_transaksi = 0

persen_diskon = 5 + x
batas_diskon = 50000 + z * 1000

print("=== MINI SISTEM KASIR KANTIN ===")
print(f"Parameter -> x = {x}, z = {z}")
print(f"Diskon: {persen_diskon}% (Minimal belanja: Rp{batas_diskon})")
print()
print("Daftar Menu:")
print("1. Nasi Goreng - Rp12000")
print("2. Mie Goreng  - Rp10000")
print("3. Es Teh      - Rp3000")
print("4. Es Jeruk    - Rp5000")
print("0. Selesai")
print()

while True:
    pilihan = int(input("Pilih menu: "))
    if pilihan == 0:
        break

    if pilihan == 1:
        nama_menu = "Nasi Goreng"
        harga = 12000
    elif pilihan == 2:
        nama_menu = "Mie Goreng"
        harga = 10000
    elif pilihan == 3:
        nama_menu = "Es Teh"
        harga = 3000
    elif pilihan == 4:
        nama_menu = "Es Jeruk"
        harga = 5000
    else:
        print("Pilihan menu tidak valid. Silakan coba lagi.")
        continue

    jumlah = int(input("Jumlah pembelian: "))
    if jumlah < 1:
        print("Jumlah pembelian minimal 1. Transaksi dibatalkan.")
        continue

    subtotal = harga * jumlah
    total_belanja += subtotal
    jumlah_transaksi += 1
    print(f"Subtotal: Rp{subtotal}")
    print()

if total_belanja >= batas_diskon:
    diskon = total_belanja * persen_diskon // 100
else:
    diskon = 0

total_bayar = total_belanja - diskon

print()
print(f"Jumlah transaksi: {jumlah_transaksi}")
print(f"Total sebelum diskon: Rp{total_belanja}")
print(f"Diskon: Rp{diskon}")
print(f"Total bayar: Rp{total_bayar}")
print("Program selesai.")
