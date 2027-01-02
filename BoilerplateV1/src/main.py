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

from datetime import datetime
import os
import subprocess
import sys
from urllib.parse import quote
import datastore as ds
import ui

NOMOR_ADMIN = "628xxxxxxxxxx"  # teks, diawali 62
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
        ds.tambah("nota", {"nama pelanggan": "Citra", "no. telpon pelanggan": "268xxxxxxxxxx", "jenis layanan": "cuci kering", "metode pembayaran": "Qris"})
        ds.tambah("nota", {"nama pelanggan": "Rizky", "no. telpon pelanggan": "268xxxxxxxxxx", "jenis layanan": "cuci", "metode pembayaran": "Tunai"})

ds.siapkan_tabel("restock", ["id", "nama barang", "jumlah barang", "tanggal restock"])
def isi_data_tabel():
    if not ds.semua("restock"):
        ds.tambah("restock", {"nama barang": "Deterjen", "jumlah barang": 10, "tanggal restock": "2026-12-01"})
        ds.tambah("restock", {"nama barang": "Pewangi", "jumlah barang": 5, "tanggal restock": "2026-12-02"})

ds.siapkan_tabel("stok_bahan", ["id", "nama barang", "jumlah barang", "waktu habis"])
 
 
def isi_stok_awal():
    if not ds.semua("stok_bahan"):
        for nama in ["Air", "Gas", "Deterjen", "Pewangi"]:
            ds.tambah("stok_bahan", {"nama barang": nama, "jumlah barang": 1})


isi_stok_awal()


ds.siapkan_tabel("pelanggan", ["id", "no hp", "nama"])
ds.siapkan_tabel("transaksi", ["id", "no hp", "layanan", "total", "metode", "status", "waktu"])
ds.siapkan_tabel("nota", ["id", "nama pelanggan", "no. telpon pelanggan", "jenis layanan", "metode pembayaran"])

JENIS_LAYANAN = {"cuci dan kering": 20000, "cuci": 10000, "keringkan": 10000}



def normalisasi_hp(no_hp):
    """08xxxxxxxxxx -> 628xxxxxxxxxx (format yang dibutuhkan WhatsApp)."""
    no_hp = "".join(c for c in no_hp if c.isdigit())
    if no_hp.startswith("0"):
        no_hp = "62" + no_hp[1:]
        return no_hp
    
    
    
def buat_nota(transaksi, nama):
    """Buat draft nota digital untuk dikirim ke WhatsApp pelanggan."""
    return (
        "*NOTA LAUNDRYQUE*\n"
        f"No. Nota  : #{int(transaksi['id']):04d}\n"
        f"Tnggal    : {transaksi.get('waktu', '-')}\n"
        f"Pelanggan : {nama}\n"
        "-------------------------------\n"
        f"Layanan   : {transaksi.get('layanan', '-')}\n"
        f"Total     : {ui.rupiah(transaksi.get('total', 0))}\n"
        f"Bayar     : {transaksi.get('metode', '-')}\n"
        f"Status    : {transaksi.get('status', '-')}\n"
        "--------------------------------\n"
        "Terima kasih sudah mencuci di LaundryQue!"
    )


def buka_WhatsApp_desktop(no_hp, pesan):
    """Buka WhatApp Desktop dengan draft pesan untuk di kirim ke pelanggan."""
    url = f"whatsapp://send?phone={no_hp}&text={quote(pesan)}"

    if sys. platform. startswith("win"):
        os.startfile(url)
    elif sys.platform.startswith("darwin"):
        subprocess.run(["open", url], check=True)
    else:
        subprocess.run(["xdg-open", url], check=True)

def susun_rekap_harian():
    """Hitung omzet, layanan, dan metode pembayaran dari transaksi hari ini."""
    hari_ini = datetime.now().strftime("%d-%m-%Y")
    daftar = [t for t in ds.semua("transaksi") if t["waktu"].startswith(hari_ini)]
    if not daftar:
        return None

    omzet = 0
    per_layanan = {}
    per_metode = {}
    for t in daftar:
        total = int(t["total"])
        omzet += total
        per_layanan[t["layanan"]] = per_layanan.get(t["layanan"], 0) + 1
        per_metode[t["metode"]] = per_metode.get(t["metode"], 0) + total

    baris = [f"*LAPORAN HARIAN LAUNDRYQUE* ({hari_ini})",
             f"Jumlah transaksi: {len(daftar)}",
             f"Total omzet: {ui.rupiah(omzet)}",
             "", "Layanan:"]
    for layanan, jumlah in per_layanan.items():
        baris.append(f"- {layanan}: {jumlah} transaksi")
    baris += ["", "Pembayaran:"]
    for metode, total in per_metode.items():
        baris.append(f"- {metode}: {ui.rupiah(total)}")
    return "\n".join(baris)

        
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

def kasir_transaksi():
    """TODO TIM: ganti nama dan isi fungsi ini

    Tuliskan di sini (dari D2/WS07):
      - User story   : (User Story 1, WS05),
          Sebagai     : karyawan/kasir Laundry Que 
          Saya ingin  : setelah membayar, sistem otomatis membuat draft struk, 
                        saya hanya perlu menyalin dan mengirimkannya ke WhatsApp pelanggan.
          Sehingga    : tidak perlu membuat struk manual.
      - Input        : nama dan nomor telpon pelanggan, jumlah tabung, jenis layanan (cuci dan kering Rp20.000, cuci Rp10.000, keringkan Rp10.000), metode pembayaran (Cash/QRIS).
      - Proses       : cek data pelanggan, jumlah tentukan harga, hitung total, konfirmasi pembayaran.
      - Output       : data pelanggan, layanan, total, dan status pembayaran.
      - Storage      : file CSV di folder data/
      - Control      : nama dan nomor telpon tidak boleh kosong dan formatnya benar, jumlah tabung lebih dari 0, layanan sudah dipilih
    """
    ui.judul("Kasir & Transaksi")
    nama = ui.input_teks("Nama pelanggan: ")
    no_hp = ui.input_teks("Nomor telpon pelanggan: ")
    if len(no_hp) < 10 or len(no_hp) > 13:
        ui.galat("Nomor telpon harus 10-13 digit.")
        return

    terdaftar = ds.cari("pelanggan", "no hp", no_hp)
    if terdaftar:
        nama = terdaftar[0]["nama"]
        ui.info(f"Pelanggan terdaftar: {nama}")

    daftar_layanan = list(JENIS_LAYANAN)
    for nomor, layanan in enumerate(daftar_layanan, 1):
        print(f"{nomor}. {layanan} ({ui.rupiah(JENIS_LAYANAN[layanan])})")
    pilihan = ui.input_teks("Pilih layanan (1-3): ")
    if pilihan not in ["1", "2", "3"]:
        ui.galat("Pilihan layanan tidak valid.")
        return
    layanan = daftar_layanan[int(pilihan) - 1]
    total = JENIS_LAYANAN[layanan]  
    metode_pembayaran = ui.input_teks("Metode pembayaran (Cash/QRIS): ")  

    print(f" Total: {ui.rupiah(total)}")
    if not ui.konfirmasi("Konfirmasi pembayaran? (y/n): "):
        ui.info("Transaksi dibatalkan.")
        return

    if not terdaftar:
        ds.tambah("pelanggan", {"no hp": no_hp, "nama": nama})
    transaksi = ds.tambah("transaksi", {
        "no hp": no_hp,
        "layanan": layanan,
        "total": total,
        "metode": metode_pembayaran,
        "status": "Lunas",
        "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
    })
    print(buat_nota(transaksi, nama))
    ui.sukses(f"Tersimpan. Kirim lewat menu Nota Digital, ID {transaksi['id']}.")


def nota_digital():
    """TODO MOD-03: ganti nama dan isi fungsi ini.


    Tuliskan di sini (dari D2/WS07):
      - User story  :(User Story 1, WS05),
            Sebagai     : karyawan/kasir Laundry Que
            Saya ingin  : setelah membayar, sistem otomatis membuat draft struk, 
                           sehingga saya hanya perlu menyalin dan mengirimkannya ke WhatsApp pelanggan. 
            Sehingga    ; saya tidak prtlu membuat struck secara manual.
      - Input       : data pelanggan dan transaksi yang sudah lunas.
      - Proses      : susun nota lalu buka chat WhatsApp no pelanggan.
      - Output      :nota transaksi yang siap dikirim ke pelanggan.
      - Storage     :data/transaksi.csv dan data/pelanggan.csv
      - Control     :nota di buat apabila data lengkap dan pembayaran lunas.
    """
    ui.judul("Nota Digital")
    daftar = ds.semua("transaksi")
    if not daftar:
        ui.info("Belum ada transaksi.")
        return

    ui.tampilkan_tabel(daftar)
    transaksi = ds.ambil("transaksi", ui.input_angka("ID transaksi", minimum=1))
    if transaksi is None:
        ui.galat("ID tidak ditemukan.")
        return

    pelanggan = ds.saring("pelanggan", "no hp", transaksi["no hp"])
    if not pelanggan:
        ui.galat("Data pelanggan tidak ditemukan.")
        return

    nota = buat_nota(transaksi, pelanggan[0]["nama"])
    print(nota)
    if not ui.konfirmasi("Kirim nota lewat WhatsApp?"):
        return
    try:
        buka_WhatsApp_desktop(transaksi["no hp"], nota)
    except (OSError, subprocess.CalledProcessError):
        ui.galat("WhatsApp Desktop tidak bisa dibuka.")
        return
    ui.info("WhatsApp Desktop terbuka. Silakan kirim nota ke pelanggan.")

   

def laporan_rekap():

    """TODO MOD-04 & MOD-05: ganti nama dan isi fungsi ini.

    Tuliskan di sini (dari D2/WS07):
      - User story  : User Story 2, WS05
          Sebagai    : karyawan/kasir Laundry Que
          Saya ingin : setelah transaksi harian selesai, sistem otomatis menghitung omzet, rekap layanan dan metode pembayaran, lalu mengirimkan laporan ke WhatsApp Admin.
          Sehingga   : saya tidak perlu menghitung omzet dan membuat laporan secara manual.
      - Input       : pilih menu, data transaksi harian, konfirmasi (y/n) kirim ke WhatsApp Admin
      - Proses      : ambil transaksi lunas hari ini, hitung jumlah transaksi, omzet, jumlah per layanan, total per metode pembayaran.
      - Output      : laporan rekap transaksi harian yang siap dikirim ke WhatsApp Admin.
      - Storage     : membaca data/transaksi.csv
      - Control     : transaksi lunas hari ini, informasi bila belum ada transaksi, no admin harus angka, konfirmasi sebelum membuka WhataApp dan pesan bila WhatsApp Desktop tidak bisa dibuka.
    """
    ui.judul("Laporan & Rekap") 
    print("1. Lihat Rekap Transaksi & Omzet hari ini")
    print("2. Kirim Laporan ke admin melalui WhatsApp")
    print("3. Kembali ke Menu Utama")
    pilihan = ui.input_pilihan("pilih", [1, 2, 0])
    if pilihan == "0":
        return


    laporan = susun_rekap_harian()
    if laporan is None:
        ui.info("Belum ada transaksi hari ini.")
        return
    print()
    print("-" * 44)
    print(laporan.replace("*", ""))
    print("-" * 44)

    if pilihan == "2":
        if not NOMOR_ADMIN.isdigit():
            ui.galat("Isi dulu NOMOR_ADMIN di main.py.")
            return
        if not ui.konfirmasi("Kirim laporan ke WhatsApp Admin?"):
            return
        try:
            buka_WhatsApp_desktop(NOMOR_ADMIN, laporan)
        except (OSError, subprocess.CalledProcessError):
            ui.galat("WhatsApp Desktop tidak bisa dibuka.")
            return
        ui.info("WhatsApp Desktop terbuka. Silakan kirim laporan ke Admin.")
    
    
def ubah_jumlah_stok():
    """Catat sisa stok. Waktu habis diisi otomatis saat jumlah menjadi 0."""
    ui.tampilkan_tabel(ds.semua("stok_bahan"))
    id_barang = ui.input_angka("ID barang", minimum=1)
    barang = ds.ambil("stok_bahan", id_barang)
    if barang is None:
        ui.galat("ID tidak ditemukan.")
        return

    jumlah = ui.input_angka("Sisa jumlah")
    waktu_habis = ""
    if jumlah == 0:
        waktu_habis = barang["waktu habis"] or datetime.now().strftime("%d-%m-%Y %H:%M")

    ds.ubah("stok_bahan", id_barang, {"jumlah barang": jumlah, "waktu habis": waktu_habis})
    ui.sukses("Stok diperbarui.")


def riwayat_barang_habis():
    """Tampilkan barang habis, lalu buka WhatsApp Admin dengan rekapan terisi."""
    daftar_habis = ds.saring("stok_bahan", "jumlah barang", "0")
    if not daftar_habis:
        ui.info("Belum ada barang yang habis.")
        return

    daftar_habis.sort(
        key=lambda b: datetime.strptime(b["waktu habis"], "%d-%m-%Y %H:%M")
    )

    baris = ["Permintaan restock Laundry Que"]
    for nomor, barang in enumerate(daftar_habis, 1):
        baris.append(f"{nomor}. {barang['nama barang']} (habis: {barang['waktu habis']})")
    baris.append("Mohon segera diisi ulang.")
    rekapan = "\n".join(baris)
    print(rekapan)

    if not NOMOR_ADMIN.isdigit():
        ui.galat("Isi dulu NOMOR_ADMIN di main.py.")
        return

    try:
        buka_WhatsApp_desktop(NOMOR_ADMIN, rekapan)
    except (OSError, subprocess.CalledProcessError):
        ui.galat("WhatsApp Desktop tidak bisa dibuka.")
        return
    ui.info("WhatsApp terbuka. Periksa pesannya, lalu tekan Send.")


def restock_barang():
    """Fitur restock bahan baku.

    User story (User Story 2, WS05):
        Sebagai    : Karyawan/kasir Laundry Que
        Saya ingin : mengirim data riwayat barang yang sudah habis, untuk
                     meminta pengisian ulang bahan baku (air, gas, sabun,
                     pewangi, dll) kepada admin.
        Sehingga   : pengajuan restock teratur dan tidak lagi bergantung
                     pada pencatatan manual.

    Input   : pilihan submenu, ID barang, dan sisa jumlah stok
    Proses  : ambil barang dengan jumlah 0, urutkan dari yang habis duluan,
              susun rekapan (nomor, nama barang, waktu habis)
    Output  : rekapan di layar dan chat WhatsApp Admin yang sudah terisi
    Storage : data/stok_bahan.csv
    Control : ID harus ada, jumlah berupa angka minimal 0, waktu habis diisi
              otomatis, informasi bila tidak ada barang habis, dan nomor
              Admin harus berupa angka
    """
    ui.judul("Restock Barang")
    print("  [1] Ubah jumlah stok")
    print("  [2] Riwayat Barang Habis")
    print("  [0] Kembali")
    pilihan = ui.input_pilihan("Pilih", ["1", "2", "0"])

    if pilihan == "1":
        ubah_jumlah_stok()
    elif pilihan == "2":
        riwayat_barang_habis()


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
    menu["Restock Barang"] = restock_barang
   # menu.update(ui.buat_menu_crud("data_utama", kolom_angka=["jumlah"]))
    return menu


# ===========================================================================
# PROGRAM UTAMA (tidak perlu diubah)
# ===========================================================================

def main():
    ui.jalankan_menu("SELAMAT DATANG DI SPINTRACK LAUNDRY", susun_menu())


if __name__ == "__main__":
    main()
