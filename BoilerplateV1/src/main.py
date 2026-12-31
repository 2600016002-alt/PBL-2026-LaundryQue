"""
MAIN - Program utama tim
PBL Level 1 | BERKAS INI DIISI OLEH MAHASISWA

Cara menjalankan (Python 3.10+):
    python src/main.py

Tiga hal yang kalian kerjakan di berkas ini:
    1. Daftarkan tabel data (nama tabel dan kolom) sesuai desain D2/WS07.
    2. Tulis fungsi fitur kalian sendiri (logika yang menjawab masalah mitra).
    3. Daftarkan fitur ke menu.

Yang TIDAK perlu kalian kerjakan:
    - Membuat berkas CSV, judul kolom, id otomatis  -> sudah di datastore.py
    - Membuat tampilan tabel, input angka, menu     -> sudah di ui.py
Baca PANDUAN.md untuk daftar fungsi dan contoh pemakaiannya.

Setiap anggota harus bisa menjelaskan seluruh isi berkas ini (dan apa yang
dilakukan tiap fungsi dari datastore.py/ui.py yang dipanggil) pada Gate 2.
Catat pemakaian template dan bantuan AI pada TPL-07.
"""

import datastore as ds
import ui


# ===========================================================================
# 1. DAFTARKAN TABEL DATA                                   <- TODO TIM
# ===========================================================================
# Dua tabel : pembuatan Nota dan restock bahan
# Contoh di bawah hanya penanda tempat. Ganti sesuai desain kalian.

ds.siapkan_tabel("data_utama", ["id", "nama", "kategori", "jumlah"])
# ds.siapkan_tabel("tabel_kedua", ["id", "...", "..."])     # tambah bila perlu
ds.siapkan_tabel("nota", ["id", "nama pelanggan", "no. telpon pelanggan", "jenis layanan", "metode pembayaran"])
def isi_data_tabel():
    if not ds.semua("nota"):
        ds.tambah("nota", {"nama pelanggan": "Citra", "no. telpon pelanggan": "08222222222", "jenis layanan": "cuci kering", "metode pembayaran": "Qris"})
        ds.tambah("nota", {"nama pelanggan": "Rizky", "no. telpon pelanggan": "08111111111", "jenis layanan": "cuci", "metode pembayaran": "Tunai"})

ds.siapkan_tabel("restock", ["id", "nama barang", "jumlah barang", "tanggal restock"])
def isi_data_tabel():
    if not ds.semua("restock"):
        ds.tambah("restock", {"nama barang": "Deterjen", "jumlah barang": 10, "tanggal restock": "2026-12-01"})
        ds.tambah("restock", {"nama barang": "Pewangi", "jumlah barang": 5, "tanggal restock": "2026-12-02"})

# ===========================================================================
# 2. FUNGSI FITUR KALIAN                                    <- TODO TIM
# ===========================================================================
# Satu user story = satu fitur = satu fungsi.
# Kerangka isi fungsi (lihat PANDUAN.md bagian 5):
#   a. Input     : minta data dari pengguna        (ui.input_...)
#   b. Validasi  : cek kondisi error (Control)     (if ... : ui.galat(...); return)
#   c. Proses    : hitung / olah data              (if, for, sum, dsb.)
#   d. Simpan    : tulis ke CSV                    (ds.tambah / ds.ubah / ds.hapus)
#   e. Output    : tampilkan hasil                 (ui.sukses / ui.tampilkan_tabel)

def fitur_1():
    """TODO TIM: ganti nama dan isi fungsi ini.

    Tuliskan di sini (dari D2/WS07):
      - User story  :(User Story 1, WS05), Sebagai karyawan/kasir Laundry Que saya ingin setelah membayar, sistem otomatis membuat draft struk, sehingga saya hanya perlu menyalin dan mengirimkannya ke WhatsApp pelanggan.
                     Sehingga tidak perlu membuat struk manual.
      - Input       :nama dan nomor telpon pelanggan, jumlah tabung, jenis layanan (cuci dan kering Rp20.000, cuci Rp10.000, keringkan Rp10.000), metode pembayaran (Cash/QRIS).
      - Proses      :cek data pelanggan, jumlah tentukan harga, hitung total, konfirmasi pembayaran.
      - Output      :data pelanggan, layanan, total, dan status pembayaran.
      - Storage     :file CSV di folder data/
      - Control     :nama dan nomor telpon tidak boleh kosong dan formatnya benar, jumlah tabung lebih dari 0, layanan sudah dipilih
    """
    ui.judul("Nota Digital")
    ui.info("Fitur ini belum dibuat oleh tim.")

def laporan_rekap():
    """TODO MOD-04 & MOD-05: ganti nama dan isi fungsi ini.

    Tuliskan di sini (dari D2/WS07):
      - User story  :
      - Input       :
      - Proses      :
      - Output      :
      - Storage     :
      - Control     :
    """
    ui.judul("Laporan & Rekap")
    ui.info("Fitur ini belum dibuat oleh tim.")  
    print("1. Lihat Rekap Transaksi & Omzet Harian")
    print("2. Kirim Laporan WHatsApp")
    print("3. Kembali ke Menu Utama")

    submenu = input("Pilih submenu: ")

    if submenu == "1":
        # MOD-04: isi kode rekap transaksi dan omzet harian disini
        print("Lihat Rekap Transaksi & Omzet Harian")

    elif submenu == "2":
        # MOD-05: isi kode kirim laporan WhatsApp disini
        print("Kirim Laporan WHatsApp")

    elif submenu == "3":
        print("Kembali ke menu utama")
    else:
        print("submenu tidak tersedia")

# ===========================================================================
# 3. SUSUN MENU                                             <- TODO TIM
# ===========================================================================

def susun_menu():
    # Lihat/Tambah/Cari/Ubah/Hapus siap pakai untuk satu tabel.
    # kolom_angka = kolom yang isinya bilangan bulat (otomatis divalidasi).
    menu = {}
    menu["Kasir & Transaksi"] = kasir_transaksi
    menu["Nota Digital"] = nota_digital
    menu["Laporan & Rekap"] = laporan_rekap
   # menu.update(ui.buat_menu_crud("data_utama", kolom_angka=["jumlah"]))
    return menu


# ===========================================================================
# PROGRAM UTAMA (tidak perlu diubah)
# ===========================================================================

def main():
    ui.jalankan_menu("SELAMAT DATANG DI SPINTRACK LAUNDRY", susun_menu())


if __name__ == "__main__":
    main()
