# Bab 6A - Penguatan Logika (Percabangan dan Perulangan)

## Parameter Pengujian
- **Nilai X**: 4

## Ringkasan Aplikasi & Kegunaan Percabangan dan Perulangan
Paket ini berisi tiga aplikasi berbasis terminal: **Program Rekap Nilai** (`01_rekap_nilai_26610004.py`), **Aplikasi Tabungan** (`02_aplikasi_tabungan_26610004.py`), dan **Sistem Pemesanan Tiket** (`03_pemesanan_tiket_26610004.py`). Perulangan (`for` dan `while`) digunakan untuk memproses data berulang atau menjalankan menu hingga kondisi berhenti terpenuhi, sedangkan percabangan (`if-elif-else`) digunakan untuk memvalidasi masukan, menentukan status atau tarif, serta mengatur alur dengan `break` dan `continue`.

## Hasil Pengujian Aktual

### 1. Latihan 1 — Rekap Nilai (`01_rekap_nilai_26610004.py`)
- **Uji 1a (3 data: 80, 50, 80)**: Total nilai `210`, Rata-rata `70.00`, Lulus `2`, Belum lulus `1`, `Program selesai.`
- **Uji 1b (Jumlah data: 0)**: `Jumlah data harus lebih dari 0.`, `Program selesai.`
- **Uji 1c (3 data: 60, 59, 74)**: Total nilai `193`, Rata-rata `64.33`, Lulus `2`, Belum lulus `1`, `Program selesai.`

### 2. Latihan 2 — Aplikasi Tabungan (`02_aplikasi_tabungan_26610004.py`)
- **Uji 2a (Tambah 50000, tarik 20000, cek saldo, keluar)**: Saldo `Rp30000`, Transaksi berhasil `2`, `Program selesai.`
- **Uji 2b (Menu 9, nominal 0, tarik melebihi saldo 10000, keluar)**: Seluruh input tidak valid ditolak; Saldo terakhir `Rp0`, Transaksi berhasil `0`, `Program selesai.`
- **Uji 2c (Tambah 14000, tarik 10000 dari saldo awal, cek saldo, keluar)**: Saldo terakhir `Rp4000`, Transaksi berhasil `2`, `Program selesai.`

### 3. Latihan 3 — Sistem Pemesanan Tiket (`03_pemesanan_tiket_26610004.py`)
- **Uji 3a (Reguler x3, Premium x2, selesai)**: Jumlah tiket `5`, Total pembelian `Rp175000`, Diskon `Rp17500`, Total bayar `Rp157500`, `Program selesai.`
- **Uji 3b (Reguler x1, VIP x2, kode 9, jumlah 0, selesai)**: Input kode/jumlah tidak valid ditolak; Jumlah tiket `3`, Total pembelian `Rp175000`, Diskon `Rp17500`, Total bayar `Rp157500`, `Program selesai.`
- **Uji 3c (Uji pribadi X + 1 = 5 tiket Reguler, selesai)**: Jumlah tiket `5`, Total pembelian `Rp125000`, Diskon `Rp0`, Total bayar `Rp125000`, `Program selesai.`
-
