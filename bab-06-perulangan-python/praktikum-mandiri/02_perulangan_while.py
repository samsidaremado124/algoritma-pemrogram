# Parameter pribadi dari NPM (26610004)
x = 4
angka_lewati = x + 1
angka_berhenti = x + 10

print(f"X = {x}")
print(f"Angka dilewati: {angka_lewati}")
print(f"Angka berhenti: {angka_berhenti}")
print()

angka = 1
jumlah_tampil = 0

while angka <= 30:
    if angka == angka_berhenti:
        break
    if angka == angka_lewati:
        angka += 1
        continue
    print(angka)
    jumlah_tampil += 1
    angka += 1

print()
print(f"Jumlah bilangan: {jumlah_tampil}")
print("Program selesai.")
