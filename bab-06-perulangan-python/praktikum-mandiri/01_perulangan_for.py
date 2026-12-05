# Parameter pribadi dari NPM (26610004)
x = 4
y = 0
z = 4

print(f"Parameter NPM -> x = {x}, y = {y}, z = {z}")
print()

# Bagian A: Urutan naik dari 1 sampai 10 + x
print("=== Bagian A: Urutan naik ===")
batas_naik = 10 + x
for i in range(1, batas_naik + 1):
    print(i)

print()

# Bagian B: Kelipatan 2 mulai dari 2, sebanyak 5 + y bilangan
print("=== Bagian B: Kelipatan 2 ===")
banyak_kelipatan = 5 + y
akhir_kelipatan = 2 * banyak_kelipatan
for i in range(2, akhir_kelipatan + 1, 2):
    print(i)

print()

# Bagian C: Urutan mundur dari 10 + x sampai 1
print("=== Bagian C: Urutan mundur ===")
batas_mundur = 10 + x
for i in range(batas_mundur, 0, -1):
    print(i)
