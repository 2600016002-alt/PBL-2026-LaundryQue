"""
UI - Lapisan tampilan dan input konsol (CLI)
PBL Level 1 | DISEDIAKAN DOSEN - JANGAN DIUBAH

Tugas berkas ini: menampilkan teks/tabel, meminta input yang sudah divalidasi,
dan menjalankan menu utama. Hanya memakai karakter ASCII supaya aman di semua
terminal (Windows, macOS, Linux).

Ringkasan fungsi:
  Tampilan
    judul(teks)                         cetak judul berbingkai
    garis(karakter="-")                 cetak garis
    info(teks) / sukses(teks) / galat(teks)   pesan berawalan [i] / [OK] / [!]
    jeda()                              tunggu ENTER
    bersihkan_layar()                   bersihkan layar terminal
    rupiah(angka)                       1500000 -> "Rp1.500.000"
    tampilkan_tabel(data, kolom=None, judul_tabel=None)
    tampilkan_rincian(baris, judul_rincian=None)
  Input (otomatis mengulang sampai valid)
    input_teks(label, boleh_kosong=False)            -> str
    input_angka(label, boleh_kosong=False, minimum=0, maksimum=None)  -> int atau None
    input_pilihan(label, pilihan)                    -> salah satu isi pilihan
    konfirmasi(pertanyaan)                           -> True / False
  Menu
    jalankan_menu(nama_program, menu)    jalankan menu utama dari kamus
    buat_menu_crud(tabel, kolom_angka=(), nama_tampil=None)
                                         menu Lihat/Tambah/Cari/Ubah/Hapus siap pakai
"""

import os

import datastore as ds

LEBAR = 64          # lebar garis dan judul
LEBAR_KOLOM_MAKS = 28   # teks yang lebih panjang dipotong di tabel


# ---------------------------------------------------------------------------
# Tampilan
# ---------------------------------------------------------------------------

def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def garis(karakter="-"):
    print(karakter * LEBAR)


def judul(teks):
    garis("=")
    print(str(teks).center(LEBAR))
    garis("=")


def info(teks):
    print(f"  [i] {teks}")


def sukses(teks):
    print(f"  [OK] {teks}")


def galat(teks):
    print(f"  [!] {teks}")


def jeda():
    input("\n  Tekan ENTER untuk lanjut...")


def rupiah(angka):
    """Format angka menjadi rupiah, misalnya 1500000 -> Rp1.500.000."""
    nilai = ds.ke_angka(angka, 0)
    return "Rp" + f"{int(round(nilai)):,}".replace(",", ".")


def _potong(teks, lebar):
    teks = str(teks)
    return teks if len(teks) <= lebar else teks[: lebar - 2] + ".."


def tampilkan_tabel(data, kolom=None, judul_tabel=None):
    """Cetak list of dict sebagai tabel.

    kolom: daftar kolom yang ditampilkan (bawaan: semua kolom baris pertama).
    """
    if judul_tabel:
        print(f"\n  {judul_tabel}")
    if not data:
        print("\n  (Data kosong)")
        return
    kolom = list(kolom) if kolom else list(data[0].keys())
    lebar = {}
    for k in kolom:
        terpanjang = max(len(str(b.get(k, ""))) for b in data)
        lebar[k] = min(LEBAR_KOLOM_MAKS, max(len(k), terpanjang))
    pemisah = "  +-" + "-+-".join("-" * lebar[k] for k in kolom) + "-+"
    print()
    print(pemisah)
    print("  | " + " | ".join(k.upper().ljust(lebar[k]) for k in kolom) + " |")
    print(pemisah)
    for b in data:
        print("  | " + " | ".join(
            _potong(b.get(k, ""), lebar[k]).ljust(lebar[k]) for k in kolom) + " |")
    print(pemisah)
    print(f"  Total: {len(data)} data")


def tampilkan_rincian(baris, judul_rincian=None):
    """Cetak satu baris (dict) dalam bentuk 'kolom : nilai'."""
    if judul_rincian:
        print(f"\n  {judul_rincian}")
    lebar = max(len(k) for k in baris)
    for k, v in baris.items():
        print(f"  {k.ljust(lebar)} : {v}")


# ---------------------------------------------------------------------------
# Input yang divalidasi
# ---------------------------------------------------------------------------

def input_teks(label, boleh_kosong=False):
    """Minta teks. Mengulang sampai tidak kosong (kecuali boleh_kosong)."""
    while True:
        nilai = input(f"  {label}: ").strip()
        if nilai or boleh_kosong:
            return nilai
        galat("Isian tidak boleh kosong.")


def input_angka(label, boleh_kosong=False, minimum=0, maksimum=None):
    """Minta bilangan bulat. Mengembalikan int, atau None bila dikosongkan
    (hanya jika boleh_kosong=True)."""
    while True:
        nilai = input(f"  {label}: ").strip()
        if nilai == "" and boleh_kosong:
            return None
        try:
            angka = int(nilai)
        except ValueError:
            galat("Masukkan angka bulat yang valid.")
            continue
        if minimum is not None and angka < minimum:
            galat(f"Angka minimal {minimum}.")
            continue
        if maksimum is not None and angka > maksimum:
            galat(f"Angka maksimal {maksimum}.")
            continue
        return angka


def input_pilihan(label, pilihan):
    """Minta salah satu dari daftar pilihan (huruf besar/kecil diabaikan).
    Mengembalikan pilihan dengan penulisan aslinya."""
    peta = {str(p).lower(): p for p in pilihan}
    while True:
        nilai = input(f"  {label} ({'/'.join(str(p) for p in pilihan)}): ").strip().lower()
        if nilai in peta:
            return peta[nilai]
        galat("Pilihan tidak tersedia.")


def konfirmasi(pertanyaan):
    """Tanya y/n. Mengembalikan True untuk y/ya, False untuk n/tidak."""
    while True:
        jawab = input(f"  {pertanyaan} (y/n): ").strip().lower()
        if jawab in ("y", "ya"):
            return True
        if jawab in ("n", "tidak"):
            return False
        galat("Jawab dengan y atau n.")


# ---------------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------------

def jalankan_menu(nama_program, menu, bersih=True):
    """Jalankan menu utama.

    menu: kamus {"Nama menu": fungsi}. Urutan kamus = urutan nomor menu.
    Kesalahan di dalam sebuah fitur ditampilkan sebagai pesan dan tidak
    menghentikan program.
    """
    daftar = list(menu.items())
    try:
        while True:
            if bersih:
                bersihkan_layar()
            judul(nama_program)
            for nomor, (nama, _) in enumerate(daftar, 1):
                print(f"  [{nomor}] {nama}")
            print("  [0] Keluar")
            garis()
            pilihan = input("  Pilih menu >> ").strip()

            if pilihan == "0":
                print("\n  Terima kasih. Program selesai.")
                break
            if pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar):
                nama, fungsi = daftar[int(pilihan) - 1]
                print()
                try:
                    fungsi()
                except ds.DataError as e:
                    galat(str(e))
                except KeyboardInterrupt:
                    print("\n  Dibatalkan.")
                except Exception as e:
                    galat(f"Terjadi kesalahan di '{nama}': {type(e).__name__}: {e}")
            else:
                galat("Pilihan tidak valid.")
            jeda()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Program dihentikan.")


def buat_menu_crud(tabel, kolom_angka=(), nama_tampil=None):
    """Buat 5 fitur siap pakai untuk satu tabel: Lihat, Tambah, Cari, Ubah, Hapus.

    tabel      : nama tabel yang sudah didaftarkan dengan ds.siapkan_tabel()
    kolom_angka: kolom yang isinya harus bilangan bulat (otomatis divalidasi)
    nama_tampil: nama di menu (bawaan: nama tabel)

    Mengembalikan kamus {"Nama menu": fungsi} yang bisa digabung ke menu utama.

    Contoh:
        menu = buat_menu_crud("produk", kolom_angka=["harga", "stok"])
        menu["Fitur saya"] = fungsi_saya
        jalankan_menu("NAMA PROGRAM", menu)
    """
    nama_tampil = nama_tampil or tabel.replace("_", " ")
    semua_kolom = ds.kolom_tabel(tabel)
    kolom_isian = semua_kolom[1:]   # tanpa id

    def minta(kolom, boleh_kosong=False):
        label = kolom.replace("_", " ").capitalize()
        if kolom in kolom_angka:
            angka = input_angka(label, boleh_kosong)
            return None if angka is None else str(angka)
        teks = input_teks(label, boleh_kosong)
        return teks if teks != "" else None

    def lihat():
        tampilkan_tabel(ds.semua(tabel), judul_tabel=f"Data {nama_tampil}")

    def tambah_baru():
        judul(f"TAMBAH {nama_tampil.upper()}")
        data = {k: minta(k) for k in kolom_isian}
        baris = ds.tambah(tabel, data)
        sukses(f"Data tersimpan dengan id {baris['id']}.")

    def cari_data():
        judul(f"CARI {nama_tampil.upper()}")
        kolom = input_pilihan("Cari di kolom", semua_kolom)
        kata = input_teks("Kata kunci")
        tampilkan_tabel(ds.cari(tabel, kolom, kata), judul_tabel="Hasil pencarian")

    def ubah_data():
        judul(f"UBAH {nama_tampil.upper()}")
        lihat()
        id_ubah = input_angka("\n  ID yang akan diubah")
        baris = ds.ambil(tabel, id_ubah)
        if baris is None:
            galat(f"ID {id_ubah} tidak ditemukan.")
            return
        info("Kosongkan isian (ENTER) bila tidak ingin mengubah.")
        baru = {}
        for k in kolom_isian:
            print(f"  {k} saat ini: {baris[k]}")
            nilai = minta(k, boleh_kosong=True)
            if nilai is not None:
                baru[k] = nilai
        if not baru:
            info("Tidak ada yang diubah.")
            return
        ds.ubah(tabel, id_ubah, baru)
        sukses("Data berhasil diubah.")

    def hapus_data():
        judul(f"HAPUS {nama_tampil.upper()}")
        lihat()
        id_hapus = input_angka("\n  ID yang akan dihapus")
        baris = ds.ambil(tabel, id_hapus)
        if baris is None:
            galat(f"ID {id_hapus} tidak ditemukan.")
            return
        if konfirmasi(f"Yakin hapus data id {id_hapus}?"):
            ds.hapus(tabel, id_hapus)
            sukses("Data berhasil dihapus.")
        else:
            info("Penghapusan dibatalkan.")

    return {
        f"Lihat {nama_tampil}": lihat,
        f"Tambah {nama_tampil}": tambah_baru,
        f"Cari {nama_tampil}": cari_data,
        f"Ubah {nama_tampil}": ubah_data,
        f"Hapus {nama_tampil}": hapus_data,
    }
