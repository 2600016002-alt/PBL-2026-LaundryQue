# Panduan Template Program CLI (Python + CSV)

PBL Level 1 | Fase Build | Untuk mahasiswa

## 1. Tujuan template

Template ini membuat kalian **fokus menulis logika yang menjawab masalah mitra**, bukan mengurus teknis penyimpanan data. Penyimpanan ke CSV, id otomatis, tampilan tabel, validasi input, dan menu utama sudah disediakan. Tugas kalian: mendaftarkan tabel, menulis fungsi fitur, dan memasangnya ke menu.

## 2. Isi paket

```
template_pbl_cli/
├── PANDUAN.md                  <- dokumen ini
├── src/                        <- TEMPLATE KOSONG untuk dipakai tim
│   ├── datastore.py            <- lapisan data CSV   (JANGAN DIUBAH)
│   ├── ui.py                   <- tampilan dan input (JANGAN DIUBAH)
│   └── main.py                 <- DIISI OLEH TIM
└── contoh_perpustakaan/        <- CONTOH yang sudah terisi (hanya untuk dipelajari)
    ├── datastore.py
    ├── ui.py
    └── main.py
```

Letakkan folder `src/` ke repositori tim. Berkas CSV akan dibuat otomatis di `src/data/`.

## 3. Cara menjalankan

Syarat: Python 3.10 atau lebih baru. Tidak perlu memasang pustaka tambahan.

```
python src/main.py
```

Untuk mencoba contoh yang sudah jadi:

```
cd contoh_perpustakaan
python main.py
```

Jangan membuka berkas `.csv` di Excel saat program berjalan, karena penyimpanan bisa gagal.

## 4. Pembagian tugas berkas

| Berkas | Siapa | Boleh diubah? |
|---|---|---|
| `datastore.py` | Disediakan dosen | Tidak. Bila menemukan bug, lapor ke mentor. |
| `ui.py` | Disediakan dosen | Tidak. Bila menemukan bug, lapor ke mentor. |
| `main.py` | **Tim kalian** | Ya, ini tempat kerja kalian. |

Walaupun tidak mengubahnya, kalian **tetap harus memahami input dan output** tiap fungsi yang kalian panggil (lihat bagian 6). Di Gate 2 kalian diminta menjelaskan kode baris demi baris, termasuk fungsi bawaan yang kalian gunakan.

## 5. Dari desain ke kode

Setiap fitur berasal dari user story di D2. Urutan kerjanya:

1. **User story** (WS05): satu user story = satu fitur = satu fungsi.
2. **IPO** (WS07): tulis Input, Proses, Output, Storage, Control untuk fitur itu.
3. **Flowchart dan pseudocode** (WS07): gambarkan alurnya, termasuk percabangan error.
4. **Fungsi Python** di `main.py`: terjemahkan langkah pseudocode satu per satu.
5. **Uji** dengan test case (kasus, input, output diharapkan, output aktual).

**Pemetaan IPO ke kode**

| Bagian IPO | Diterjemahkan menjadi |
|---|---|
| Input | `ui.input_teks(...)`, `ui.input_angka(...)`, `ui.input_pilihan(...)` |
| Process | `if`, `for`, hitungan, `sum`, kamus |
| Output | `ui.sukses(...)`, `ui.info(...)`, `ui.tampilkan_tabel(...)` |
| Storage | `ds.tambah(...)`, `ds.ubah(...)`, `ds.hapus(...)` |
| Control (error) | `if kondisi_salah:` lalu `ui.galat("pesan")` dan `return` |

**Kerangka fungsi fitur** (ganti isinya sesuai fitur kalian):

```python
def nama_fitur():
    ui.judul("NAMA FITUR")

    # a. Input
    nilai = ui.input_angka("Masukkan sesuatu")

    # b. Validasi (Control)
    data = ds.ambil("nama_tabel", nilai)
    if data is None:
        ui.galat("Data tidak ditemukan.")
        return                     # hentikan fitur bila error

    # c. Proses
    hasil = ds.ke_angka(data["kolom_angka"]) * 2

    # d. Simpan
    ds.ubah("nama_tabel", nilai, {"kolom_angka": str(hasil)})

    # e. Output
    ui.sukses(f"Berhasil. Hasil: {hasil}")
```

## 6. Kamus fungsi

### `datastore.py` (dipanggil dengan `import datastore as ds`)

| Fungsi | Fungsi | Mengembalikan |
|---|---|---|
| `ds.siapkan_tabel("nama", ["id", "kolom2", ...])` | Mendaftarkan tabel dan membuat CSV bila belum ada. Kolom pertama wajib `id`. | tidak ada |
| `ds.kolom_tabel("nama")` | Daftar nama kolom | list |
| `ds.semua("nama")` | Semua baris tabel | list of dict (nilai berupa teks); kosong = `[]` |
| `ds.ambil("nama", id)` | Satu baris berdasarkan id | dict, atau `None` bila tidak ada |
| `ds.tambah("nama", {"kolom": "nilai"})` | Menambah baris baru (id otomatis) | dict baris yang tersimpan |
| `ds.ubah("nama", id, {"kolom": "nilai baru"})` | Mengubah kolom tertentu | `True` / `False` |
| `ds.hapus("nama", id)` | Menghapus baris | `True` / `False` |
| `ds.cari("nama", "kolom", "kata")` | Baris yang kolomnya **mengandung** kata | list of dict |
| `ds.saring("nama", "kolom", "nilai")` | Baris yang kolomnya **sama persis** dengan nilai | list of dict |
| `ds.ke_angka("12")` | Mengubah teks menjadi angka dengan aman | int / float (atau nilai bawaan, `0`) |

**Penting:** semua isi CSV berupa **teks**. `"10" + "5"` hasilnya `"105"`, bukan `15`. Gunakan `ds.ke_angka(...)` sebelum menghitung, dan `str(...)` sebelum menyimpan.

### `ui.py` (dipanggil dengan `import ui`)

| Fungsi | Kegunaan |
|---|---|
| `ui.judul("TEKS")` | Judul berbingkai |
| `ui.info("...")`, `ui.sukses("...")`, `ui.galat("...")` | Pesan berawalan `[i]`, `[OK]`, `[!]` |
| `ui.input_teks("Label")` | Minta teks (tidak boleh kosong) |
| `ui.input_angka("Label")` | Minta bilangan bulat, mengulang sampai valid. Opsi: `minimum=`, `maksimum=`, `boleh_kosong=True` |
| `ui.input_pilihan("Label", ["a", "b"])` | Minta salah satu pilihan |
| `ui.konfirmasi("Yakin?")` | Tanya y/n, mengembalikan `True` / `False` |
| `ui.tampilkan_tabel(data, ["kolom1", "kolom2"], "Judul")` | Cetak tabel (kolom dan judul opsional) |
| `ui.tampilkan_rincian(baris)` | Cetak satu baris sebagai `kolom : nilai` |
| `ui.rupiah(15000)` | `Rp15.000` |
| `ui.buat_menu_crud("tabel", kolom_angka=[...])` | Menu Lihat/Tambah/Cari/Ubah/Hapus siap pakai |
| `ui.jalankan_menu("JUDUL", menu)` | Menjalankan menu utama dari kamus `{"Nama": fungsi}` |

## 7. Cara menambah menu

Daftarkan fungsi kalian di `susun_menu()` pada `main.py`:

```python
def susun_menu():
    menu = {}
    menu["Nama fitur kalian"] = nama_fungsi_kalian
    menu.update(ui.buat_menu_crud("nama_tabel", kolom_angka=["harga"]))
    return menu
```

Urutan di kamus = urutan nomor menu. Kesalahan di dalam satu fitur ditampilkan sebagai pesan dan tidak menutup program, tetapi pesan itu tetap menunjukkan bug yang harus kalian perbaiki.

## 8. Resep manipulasi data

Semua contoh di bawah memakai Python biasa. Ganti nama tabel dan kolom dengan milik kalian.

```python
data = ds.semua("tabel")

# Menjumlahkan kolom angka
total = sum(ds.ke_angka(b["kolom"]) for b in data)

# Menyaring baris dengan syarat sendiri
besar = [b for b in data if ds.ke_angka(b["kolom"]) > 10]

# Menyaring sama persis (bawaan datastore)
aktif = ds.saring("tabel", "status", "aktif")

# Menghitung per kelompok memakai kamus
jumlah = {}
for b in data:
    jumlah[b["kategori"]] = jumlah.get(b["kategori"], 0) + 1

# Mengurutkan dari terbesar
urut = sorted(data, key=lambda b: ds.ke_angka(b["kolom"]), reverse=True)

# Mencari nilai terbesar
terbesar = max(data, key=lambda b: ds.ke_angka(b["kolom"])) if data else None

# Menggabungkan dua tabel lewat kamus (id -> nama)
nama_dari_id = {b["id"]: b["nama"] for b in ds.semua("tabel_master")}
for t in ds.semua("tabel_transaksi"):
    print(nama_dari_id.get(t["id_master"], "(tidak ditemukan)"))
```

Selalu pikirkan **tabel kosong**: `max()` pada list kosong menyebabkan error, jadi periksa `if data:` dulu.

## 9. Kesalahan yang sering terjadi

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `Tabel '...' belum didaftarkan` | Lupa `ds.siapkan_tabel(...)` di `main.py` | Daftarkan tabel di bagian 1 `main.py` |
| `Kolom di xxx.csv berbeda dengan kolom yang didaftarkan` | Kolom diubah setelah CSV terlanjur dibuat | Samakan kolom, atau hapus `data/xxx.csv` bila hanya data uji |
| Hasil hitung `"105"` bukan `15` | Tidak memakai `ds.ke_angka` | Ubah ke angka dulu |
| `TypeError` saat menyimpan angka | Nilai bukan teks | Gunakan `str(nilai)` |
| `Berkas ... tidak bisa ditulis` | CSV sedang dibuka di Excel | Tutup Excel |
| `ModuleNotFoundError: datastore` | `main.py` dijalankan dari folder yang tidak memuat `datastore.py` | Jalankan `python src/main.py` dari folder proyek, dan pastikan 3 berkas ada satu folder |
| Data hilang saat pindah folder | CSV tersimpan di `data/` di samping `datastore.py` | Salin juga folder `data/` bila ingin membawa datanya |
| Error di `max()` / pembagian nol | Data kosong | Periksa `if data:` sebelum menghitung |

## 10. Aturan pengerjaan

1. **Jangan menyalin contoh perpustakaan.** Pelajari polanya (tabel, IPO, validasi, simpan, tampilkan), lalu rancang fitur untuk masalah mitra kalian sendiri dari D2.
2. **Satu fitur = satu user story.** Setiap fungsi harus bisa ditelusuri ke user story, acceptance criteria, dan IPO di D2/WS07.
3. **Catat bantuan AI dan pemakaian template** pada TPL-07, termasuk bagian yang kalian ubah dan cara kalian memverifikasinya.
4. **Commit ke Git secara berkala** dengan pesan jelas (`feat:`, `fix:`, `docs:`). Kontribusi tiap anggota terlihat dari riwayat commit.
5. **Catat uji coba** di `test_log.md` (kasus, input, output diharapkan, output aktual, status, perbaikan).
6. **Gate 2:** setiap anggota menjelaskan kode baris demi baris dan menjalankan uji. Pastikan kalian paham, bukan hanya program berjalan.

## 11. Checklist sebelum Gate 2

- [ ] Semua tabel terdaftar di `main.py` dan kolomnya sesuai desain D2
- [ ] Setiap user story utama sudah menjadi satu fungsi dan terpasang di menu
- [ ] Setiap fungsi memuat kasus error dari bagian Control di IPO
- [ ] Program dijalankan dari repositori bersih dengan `python src/main.py` dan berhasil
- [ ] Test log terisi, termasuk kasus gagal dan perbaikannya
- [ ] TPL-07 (AI disclosure) dan Decision Log diperbarui
- [ ] Setiap anggota bisa menjelaskan bagian yang ia kerjakan dan fungsi bawaan yang dipakai

## 12. Mempelajari contoh perpustakaan

Jalankan contoh, lalu perhatikan:

1. Tabel `buku` (data master) dan `peminjaman` (data transaksi) dihubungkan lewat `id_buku`.
2. Docstring tiap fungsi fitur memuat user story dan IPO. Bandingkan dengan kodenya.
3. Pada `pinjam_buku()`, temukan bagian Input, Validasi (Control), Proses, Simpan, dan Output.
4. Pada `rekap_peminjaman()`, temukan empat jenis manipulasi data: menjumlahkan, menyaring, menghitung per kelompok, dan mengurutkan.
5. Coba sengaja memasukkan id yang salah, stok habis, dan angka negatif. Perhatikan pesan error dan bagian kode yang menanganinya.
