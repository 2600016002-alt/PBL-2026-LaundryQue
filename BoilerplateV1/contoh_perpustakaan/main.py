"""
CONTOH PENERAPAN - Peminjaman Buku Perpustakaan Mini
PBL Level 1 | HANYA CONTOH untuk memahami cara memakai template.

Domain ini sengaja berbeda dari kasus mitra. Jangan disalin mentah: pelajari
POLA-nya (tabel, IPO, validasi, simpan, tampilkan), lalu rancang fitur
untuk masalah mitra kalian sendiri dari D2/WS07.

Cara menjalankan:
    python main.py            (dari dalam folder contoh_perpustakaan)

Alur dari desain ke kode pada contoh ini:
    User story  -> IPO -> flowchart/pseudocode -> fungsi Python
    Setiap fungsi fitur di bawah memuat IPO-nya di docstring.
"""

import datetime

import datastore as ds
import ui


# ===========================================================================
# 1. TABEL DATA
# ===========================================================================
# Dua tabel: buku (data master) dan peminjaman (data transaksi).
# id_buku di peminjaman menunjuk ke id di tabel buku.

ds.siapkan_tabel("buku", ["id", "judul", "penulis", "stok"])
ds.siapkan_tabel("peminjaman", ["id", "id_buku", "peminjam", "tanggal", "status"])
ds.siapkan_tabel("karyawan", ["id", "nama_karyawan", "jabatan"])

def isi_data_contoh():
    """Isi 3 buku contoh hanya bila tabel buku masih kosong."""
    if not ds.semua("buku"):
        ds.tambah("buku", {"judul": "Dasar Pemrograman Python", "penulis": "A. Santoso", "stok": "3"})
        ds.tambah("buku", {"judul": "Analisis Sistem Informasi", "penulis": "B. Lestari", "stok": "2"})
        ds.tambah("buku", {"judul": "Statistika Dasar", "penulis": "C. Pratama", "stok": "1"})


def daftar_peminjaman_lengkap(data_peminjaman):
    """Tambahkan kolom 'judul' ke data peminjaman (gabung dua tabel lewat kamus)."""
    judul_buku = {b["id"]: b["judul"] for b in ds.semua("buku")}
    hasil = []
    for p in data_peminjaman:
        baris = dict(p)
        baris["judul"] = judul_buku.get(p["id_buku"], "(buku dihapus)")
        hasil.append(baris)
    return hasil


# ===========================================================================
# 2. FUNGSI FITUR
# ===========================================================================

def pinjam_buku():
    """User story: Sebagai petugas, saya ingin mencatat peminjaman buku
    agar stok buku selalu sesuai dengan buku yang masih ada di rak.

    IPO
      Input   : id buku, nama peminjam
      Proses  : cek buku ada -> cek stok > 0 -> catat peminjaman -> stok dikurangi 1
      Output  : pesan berhasil / pesan error
      Storage : tabel peminjaman (baris baru), tabel buku (stok berubah)
      Control : id buku tidak ditemukan; stok habis
    """
    ui.judul("PINJAM BUKU")
    ui.tampilkan_tabel(ds.semua("buku"), ["id", "judul", "stok"])

    # a. Input
    id_buku = ui.input_angka("\n  ID buku yang dipinjam")

    # b. Validasi (Control)
    buku = ds.ambil("buku", id_buku)
    if buku is None:
        ui.galat(f"Buku dengan ID {id_buku} tidak ditemukan.")
        return
    stok = ds.ke_angka(buku["stok"])        # CSV menyimpan teks -> ubah ke angka
    if stok <= 0:
        ui.galat(f"Stok '{buku['judul']}' habis, tidak bisa dipinjam.")
        return

    peminjam = ui.input_teks("Nama peminjam")

    # c. Proses + d. Simpan
    hari_ini = datetime.date.today().isoformat()
    ds.tambah("peminjaman", {
        "id_buku": str(id_buku),
        "peminjam": peminjam,
        "tanggal": hari_ini,
        "status": "dipinjam",
    })
    ds.ubah("buku", id_buku, {"stok": str(stok - 1)})

    # e. Output
    ui.sukses(f"'{buku['judul']}' dipinjam oleh {peminjam}. Sisa stok: {stok - 1}.")


def kembalikan_buku():
    """User story: Sebagai petugas, saya ingin mencatat pengembalian buku
    agar stok bertambah dan daftar buku yang sedang dipinjam selalu akurat.

    IPO
      Input   : id peminjaman
      Proses  : cek data ada -> cek status masih 'dipinjam' -> ubah status -> stok + 1
      Output  : pesan berhasil / pesan error
      Storage : tabel peminjaman (status), tabel buku (stok)
      Control : id tidak ditemukan; buku sudah dikembalikan; buku sudah dihapus
    """
    ui.judul("KEMBALIKAN BUKU")
    aktif = ds.saring("peminjaman", "status", "dipinjam")
    if not aktif:
        ui.info("Tidak ada buku yang sedang dipinjam.")
        return
    ui.tampilkan_tabel(daftar_peminjaman_lengkap(aktif),
                       ["id", "judul", "peminjam", "tanggal"],
                       "Sedang dipinjam")

    id_pinjam = ui.input_angka("\n  ID peminjaman yang dikembalikan")
    pinjam = ds.ambil("peminjaman", id_pinjam)
    if pinjam is None:
        ui.galat(f"Peminjaman dengan ID {id_pinjam} tidak ditemukan.")
        return
    if pinjam["status"] != "dipinjam":
        ui.galat("Buku ini sudah dikembalikan sebelumnya.")
        return

    ds.ubah("peminjaman", id_pinjam, {"status": "kembali"})

    buku = ds.ambil("buku", pinjam["id_buku"])
    if buku is None:
        ui.info("Status diubah, tetapi bukunya sudah tidak ada di daftar buku.")
        return
    stok = ds.ke_angka(buku["stok"])
    ds.ubah("buku", buku["id"], {"stok": str(stok + 1)})
    ui.sukses(f"'{buku['judul']}' dikembalikan. Stok sekarang: {stok + 1}.")


def lihat_peminjaman():
    """Tampilkan seluruh riwayat peminjaman beserta judul bukunya."""
    ui.judul("RIWAYAT PEMINJAMAN")
    data = daftar_peminjaman_lengkap(ds.semua("peminjaman"))
    ui.tampilkan_tabel(data, ["id", "judul", "peminjam", "tanggal", "status"])


def rekap_peminjaman():
    """User story: Sebagai kepala perpustakaan, saya ingin melihat ringkasan
    peminjaman agar tahu buku mana yang paling sering dipinjam.

    IPO
      Input   : (tidak ada)
      Proses  : hitung jumlah judul, total stok, jumlah dipinjam, peminjaman per buku
      Output  : ringkasan angka dan daftar buku terpopuler
      Storage : tidak ada perubahan data (hanya membaca)
      Control : data kosong -> tampilkan pesan, bukan error
    """
    ui.judul("REKAP PEMINJAMAN")
    buku = ds.semua("buku")
    peminjaman = ds.semua("peminjaman")
    if not peminjaman:
        ui.info("Belum ada data peminjaman.")
        return

    # Manipulasi data 1: menjumlahkan kolom angka
    total_stok = sum(ds.ke_angka(b["stok"]) for b in buku)
    # Manipulasi data 2: menyaring lalu menghitung
    sedang_dipinjam = len(ds.saring("peminjaman", "status", "dipinjam"))
    # Manipulasi data 3: menghitung per kelompok memakai kamus
    jumlah_per_buku = {}
    for p in peminjaman:
        jumlah_per_buku[p["id_buku"]] = jumlah_per_buku.get(p["id_buku"], 0) + 1
    # Manipulasi data 4: mengurutkan dari terbesar
    urutan = sorted(jumlah_per_buku.items(), key=lambda x: x[1], reverse=True)

    print(f"  Jumlah judul buku        : {len(buku)}")
    print(f"  Total stok di rak        : {total_stok}")
    print(f"  Total peminjaman         : {len(peminjaman)}")
    print(f"  Sedang dipinjam          : {sedang_dipinjam}")

    judul_buku = {b["id"]: b["judul"] for b in buku}
    tabel = [{"peringkat": str(i), "judul": judul_buku.get(id_b, "(dihapus)"),
              "dipinjam": str(n)} for i, (id_b, n) in enumerate(urutan, 1)]
    ui.tampilkan_tabel(tabel, judul_tabel="Buku paling sering dipinjam")


# ===========================================================================
# 3. MENU
# ===========================================================================

def susun_menu():
    menu = {}
    menu["Pinjam buku"] = pinjam_buku
    menu["Kembalikan buku"] = kembalikan_buku
    menu["Riwayat peminjaman"] = lihat_peminjaman
    menu["Rekap peminjaman"] = rekap_peminjaman
    # CRUD siap pakai untuk data master buku (stok divalidasi sebagai angka)
    menu.update(ui.buat_menu_crud("buku", kolom_angka=["stok"]))
    return menu


def main():
    isi_data_contoh()
    ui.jalankan_menu("PERPUSTAKAAN MINI (CONTOH)", susun_menu())


if __name__ == "__main__":
    main()
