print("=== PROGRAM REKAP NILAI ===")
x = 4
n = int(input("Jumlah data: "))

if n <= 0:
    print("Jumlah data harus lebih dari 0.")
else:
    total_nilai = 0
    jumlah_lulus = 0
    jumlah_belum = 0

    for i in range(1, n + 1):
        nilai = int(input(f"Nilai ke-{i}: "))
        total_nilai += nilai
        if nilai >= 60:
            print("Status: Lulus")
            jumlah_lulus += 1
        else:
            print("Status: Belum lulus")
            jumlah_belum += 1

    rata_rata = total_nilai / n
    print()
    print("=== HASIL REKAP ===")
    print(f"Total nilai: {total_nilai}")
    print(f"Rata-rata: {rata_rata:.2f}")
    print(f"Lulus: {jumlah_lulus}")
    print(f"Belum lulus: {jumlah_belum}")

print("Program selesai.")
