"""
DATASTORE - Lapisan penyimpanan data CSV
PBL Level 1 | DISEDIAKAN DOSEN - JANGAN DIUBAH

Tugas berkas ini: menyimpan dan memanggil data dari berkas CSV.
Mahasiswa TIDAK perlu mengurus pembuatan berkas, judul kolom, id otomatis,
atau encoding. Cukup memanggil fungsi di bawah ini dari main.py.

Aturan penting:
  - Satu tabel = satu berkas CSV di folder "data/" (dibuat otomatis).
  - Kolom pertama setiap tabel WAJIB bernama "id" (diisi otomatis: 1, 2, 3, ...).
  - Semua nilai yang dibaca dari CSV berbentuk TEKS (string).
    Ubah ke angka dengan ke_angka() sebelum dihitung.
  - Berkas ini tidak memakai input() dan print(). Tampilan ada di ui.py.

Ringkasan fungsi:
  siapkan_tabel(nama, kolom)        daftarkan tabel, buat CSV bila belum ada
  kolom_tabel(nama)                 daftar nama kolom tabel
  semua(nama)                       semua baris (list of dict)
  ambil(nama, id_)                  satu baris berdasarkan id, atau None
  tambah(nama, data)                tambah baris baru, mengembalikan baris + id
  ubah(nama, id_, data_baru)        ubah kolom tertentu, True bila berhasil
  hapus(nama, id_)                  hapus baris, True bila berhasil
  cari(nama, kolom, kata_kunci)     baris yang kolomnya MENGANDUNG kata kunci
  saring(nama, kolom, nilai)        baris yang kolomnya SAMA DENGAN nilai
  ke_angka(teks, bawaan=0)          ubah teks ke angka dengan aman
"""

import csv
import os

# Folder data berada di samping berkas ini, apa pun folder kerja terminalnya
FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

# Catatan tabel yang sudah didaftarkan: {nama_tabel: [daftar kolom]}
_KOLOM = {}


class DataError(Exception):
    """Kesalahan data/CSV. Pesannya aman ditampilkan langsung ke pengguna."""


# ---------------------------------------------------------------------------
# Fungsi internal (diawali garis bawah, tidak dipanggil dari main.py)
# ---------------------------------------------------------------------------

def _path(nama):
    return os.path.join(FOLDER_DATA, nama + ".csv")


def _cek_terdaftar(nama):
    if nama not in _KOLOM:
        raise DataError(
            f"Tabel '{nama}' belum didaftarkan. "
            f"Panggil siapkan_tabel('{nama}', [...kolom...]) dulu."
        )


def _cek_kolom(nama, kolom):
    if kolom not in _KOLOM[nama]:
        raise DataError(
            f"Kolom '{kolom}' tidak ada di tabel '{nama}'. "
            f"Kolom yang tersedia: {', '.join(_KOLOM[nama])}"
        )


def _tulis(nama, baris):
    """Tulis ulang seluruh tabel. Ditulis ke berkas sementara dulu supaya
    berkas asli tidak rusak bila terjadi kegagalan di tengah penulisan."""
    path = _path(nama)
    sementara = path + ".tmp"
    try:
        with open(sementara, "w", newline="", encoding="utf-8") as f:
            penulis = csv.DictWriter(f, fieldnames=_KOLOM[nama])
            penulis.writeheader()
            penulis.writerows(baris)
        os.replace(sementara, path)
    except PermissionError:
        if os.path.exists(sementara):
            os.remove(sementara)
        raise DataError(
            f"Berkas {nama}.csv tidak bisa ditulis. "
            "Kemungkinan sedang dibuka di Excel. Tutup dulu lalu coba lagi."
        )


def _id_baru(baris):
    """id terbesar + 1. Baris dengan id non-angka diabaikan."""
    terbesar = 0
    for b in baris:
        try:
            terbesar = max(terbesar, int(b["id"]))
        except ValueError:
            pass
    return terbesar + 1


# ---------------------------------------------------------------------------
# Fungsi yang dipakai mahasiswa
# ---------------------------------------------------------------------------

def siapkan_tabel(nama, kolom):
    """Daftarkan tabel dan buat berkas CSV-nya bila belum ada.

    Contoh:
        siapkan_tabel("produk", ["id", "nama", "harga", "stok"])
    """
    if not nama or not nama.replace("_", "").isalnum():
        raise DataError("Nama tabel hanya boleh huruf, angka, dan garis bawah.")
    kolom = list(kolom)
    if not kolom or kolom[0] != "id":
        raise DataError("Kolom pertama wajib bernama 'id'.")
    if len(set(kolom)) != len(kolom):
        raise DataError("Nama kolom tidak boleh kembar.")

    os.makedirs(FOLDER_DATA, exist_ok=True)
    path = _path(nama)
    if not os.path.exists(path):
        _KOLOM[nama] = kolom
        _tulis(nama, [])
    else:
        with open(path, "r", newline="", encoding="utf-8-sig") as f:
            judul = next(csv.reader(f), [])
        if judul != kolom:
            raise DataError(
                f"Kolom di {nama}.csv ({', '.join(judul)}) berbeda dengan kolom "
                f"yang didaftarkan ({', '.join(kolom)}). Samakan keduanya, atau "
                f"hapus data/{nama}.csv bila datanya hanya data uji."
            )
    _KOLOM[nama] = kolom


def kolom_tabel(nama):
    """Kembalikan daftar nama kolom tabel."""
    _cek_terdaftar(nama)
    return list(_KOLOM[nama])


def semua(nama):
    """Kembalikan semua baris tabel sebagai list of dict (nilai bertipe teks).
    Tabel kosong menghasilkan list kosong [].
    """
    _cek_terdaftar(nama)
    with open(_path(nama), "r", newline="", encoding="utf-8-sig") as f:
        hasil = []
        for baris in csv.DictReader(f):
            # Kolom yang hilang di CSV dianggap teks kosong
            hasil.append({k: (baris.get(k) or "") for k in _KOLOM[nama]})
    return hasil


def ambil(nama, id_):
    """Kembalikan satu baris (dict) dengan id tertentu, atau None bila tidak ada."""
    for baris in semua(nama):
        if baris["id"] == str(id_).strip():
            return baris
    return None


def tambah(nama, data):
    """Tambah satu baris baru. id diisi otomatis.

    data: dict berisi kolom => nilai (tanpa 'id'). Kolom yang tidak disebut
    diisi teks kosong. Mengembalikan baris yang tersimpan (lengkap dengan id).

    Contoh:
        baris = tambah("produk", {"nama": "Gula", "harga": "15000", "stok": "5"})
        print(baris["id"])
    """
    _cek_terdaftar(nama)
    for k in data:
        if k == "id":
            raise DataError("Kolom 'id' diisi otomatis, jangan disertakan.")
        _cek_kolom(nama, k)
    baris = semua(nama)
    baru = {k: str(data.get(k, "")) for k in _KOLOM[nama]}
    baru["id"] = str(_id_baru(baris))
    baris.append(baru)
    _tulis(nama, baris)
    return baru


def ubah(nama, id_, data_baru):
    """Ubah kolom tertentu pada baris dengan id tertentu.
    Hanya kolom di data_baru yang berubah. Mengembalikan True bila ditemukan.

    Contoh:
        ubah("produk", 3, {"stok": "8"})
    """
    _cek_terdaftar(nama)
    for k in data_baru:
        if k == "id":
            raise DataError("Kolom 'id' tidak boleh diubah.")
        _cek_kolom(nama, k)
    baris = semua(nama)
    for b in baris:
        if b["id"] == str(id_).strip():
            for k, v in data_baru.items():
                b[k] = str(v)
            _tulis(nama, baris)
            return True
    return False


def hapus(nama, id_):
    """Hapus baris dengan id tertentu. Mengembalikan True bila berhasil."""
    _cek_terdaftar(nama)
    baris = semua(nama)
    sisa = [b for b in baris if b["id"] != str(id_).strip()]
    if len(sisa) == len(baris):
        return False
    _tulis(nama, sisa)
    return True


def cari(nama, kolom, kata_kunci):
    """Baris yang isi kolomnya MENGANDUNG kata kunci (huruf besar/kecil diabaikan).

    Contoh:
        cari("produk", "nama", "ber")   # menemukan "Beras", "Bersih", dst.
    """
    _cek_terdaftar(nama)
    _cek_kolom(nama, kolom)
    kunci = str(kata_kunci).strip().lower()
    return [b for b in semua(nama) if kunci in b[kolom].lower()]


def saring(nama, kolom, nilai):
    """Baris yang isi kolomnya SAMA PERSIS dengan nilai (huruf besar/kecil diabaikan).

    Contoh:
        saring("peminjaman", "status", "dipinjam")
    """
    _cek_terdaftar(nama)
    _cek_kolom(nama, kolom)
    target = str(nilai).strip().lower()
    return [b for b in semua(nama) if b[kolom].strip().lower() == target]


def ke_angka(teks, bawaan=0):
    """Ubah teks dari CSV menjadi angka (int bila bulat, float bila desimal).
    Bila gagal (kosong atau bukan angka), mengembalikan nilai bawaan.

    Contoh:
        ke_angka("12")      -> 12
        ke_angka("2.5")     -> 2.5
        ke_angka("")        -> 0
        ke_angka("abc", -1) -> -1
    """
    try:
        return int(teks)
    except (ValueError, TypeError):
        pass
    try:
        return float(teks)
    except (ValueError, TypeError):
        return bawaan
