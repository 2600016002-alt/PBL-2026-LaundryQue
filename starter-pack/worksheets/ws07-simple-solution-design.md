# WORKBOOK: LEMBAR KERJA MAHASISWA (WS07)
## Simple Solution Design — IPO, Flowchart & Pseudocode

### INFORMASI UTAMA
* **Mata Kuliah:** Konsep Sistem Informasi (KSI)
* **Kerangka Kerja:** Project-Based Learning (PBL) Level 1
* **Learning Moment:** Fase 4: Design (Minggu 5–6)
* **Sub-CPMK / SFIA:** S-03.1 (Intermediate) | SFIA ARCH L2, DESN L2
* **Keterkaitan Deliverable:** Sumber utama pembuatan Deliverable D2 (System & Solution Design - TPL-02)
* **Phase Lead:** Mahasiswa D (Phase Lead 4 — Design)

---

### RUANG KERJA TIM (WORKSPACE)

#### 1. IDENTIFIKASI KELOMPOK & SOLUSI
* **Nama Tim:** Tim Bugenvil
* **Nama UMKM Mitra:** Laundry Que
* **Judul Solusi SI:** Pembuatan dan pengiriman Nota ke Pelanggan, restock barang dan rekapitulasi laundry ke Admin
* **Phase Lead 4 (Design):** Lailatul Fitriyah

---

#### 2. PEMETAAN ARSITEKTUR 4 LAPISAN SI (M05)
Petakan solusi Anda ke dalam 4 lapisan arsitektur terintegrasi:

| Lapisan Arsitektur | Komponen Solusi Tim | Keterangan & Batasan |
| :--- | :--- | :--- |
| **1. Process Layer** *(Alur Kerja To-Be)* | 1.Kasir memasukkan data transaksi pelanggan ke sistem Phyton. 2.Sistem menghitung total pembayaran secara otomatis. 4. Sistem menghitung total omzet harian, 5.Sistem mengelompokkan metode pembayaran yang di pilih pelanggan 6.Sistem mengelompokkan berdasarkan jenis layanan yang di pilih oleh pelanggan 7. Mengirim nota ke pelanggan. 8. Mengirim permintaan restock ke Admin 9. mengirim rekapitulasi ke Admin.| Alur transaksi, restock dan rekapitulasi kasir To-Be lebih efisien dibandingkan As-Is karena mengurangi pencatatan manual. |
| **2. Data Layer** *(Struktur Data Logis)* | 1. Tabel Data Pelanggan. 2. Tabel Transaksi. 3. Tabel Nota Pembayaran. 4.Tabel Restock Barang. 5. Tabel Rekapitulasi.| Entitas data disimpan dalam sistem Phyton dan saling berkaitan sesuai kebutuhan operasional Laundry Que. |
| **3. Application Layer** *(Modul Program)* | 1. Phyton sebagai aplikasi utama. 2. Form input transaksi. 3. Rumus otomatis untuk menghitung total pembayaran dan rekapitulasi harian. 4. Template nota pembayaran. 5.Template restock barang. 6.Template rekapitulasi harian. | Modul utama: Input transaksi, hitung total, pembuatan nota, pembuatan draft restock barang dan draft rekapitulasi harian. |
| **4. Infrastructure Layer** *(Perangkat Fisik)* |1. Laptop atau komputer kasir. 2. Smartphone karyawan. 3. Koneksi internet Wi-Fi atau data seluler. 4. sistem Phyton. 5. Sistem operasi Windows atau Android. | Hardware: Smartphone POS; Net: Wi-Fi/4G; OS: Windows/Android. |

---

#### 3. SPESIFIKASI IPO (INPUT - PROCESSING - OUTPUT - STORAGE - CONTROL)
* **Fitur Fungsional Utama:** Pengiriman Nota Laundry Que

* **Input:**
  * Nama pelanggan
  * no.telpon pelanggan di awali 62XXXXXXXXXXXX
  * jumlah tabung yang di pakai
  * jenis layanan: pertabung
      cuci dan kering : Rp20000
                   * cuci : Rp10000
                   * keringkan : Rp10000
  * metode pembayaran : * Qris
                        * Cash
  *karyawan menekan tombol Send pada WhatsApp
  
* **Processing:**
 1.Kasir memasukkan nama dan nomor telepon pelanggan.
 2.Sistem memeriksa data pelanggan di database.
 3.Jika pelanggan baru, sistem memasukkan data pelanggan ke database.
 4.Jika pelanggan lama, sistem menggunakan data yang sudah tersedia.
 5.Kasir memilih jenis layanan laundry.
 6.Sistem menentukan harga berdasarkan layanan yang dipilih.
 7.Kasir memilih metode pembayaran (Cash atau QRIS).
 8.Kasir mengonfirmasi apakah pembayaran sudah diterima.
 9.Jika pembayaran sudah lunas, sistem membuat nota.
 10.Sistem mengirimkan nota melalui WhatsApp pelanggan.

* **Output:**
  * Informasi nama pelanggan
  * Nomor telpon pelanggan
  * Jenis layanan yang di pilih
  * Metode pembayaran
  * Status pembayaran lunas
  * Nota transaksi yang dikirim otomatis melalui WhatsApp pelanggan.

* **Storage:**
  * Menyimpan data pelanggan , jenis layanan, dan pembayaran di file CSV.

* **Control (Error Handling):**
  * memastikan nama pelanggan den nomor telpon tidak kosong
  * memastikan nomor telpon di isi dengan format yang benar
  * memastikan jumlah tabung yang di gunakan lebih dari 0
  * memastikan jumlah layanan sudah dipilih
  * sistem menghitung ulang total pembayaran berdasarkan jumlah tabung dan jenis layanan yang dipilih pelanggan.
  * no telpon di awali dengan 62XXXXXXXXXXX
  * nota di kirim apabila transaksi sudah lunas.


* **Fitur Fungsional Utama:** Rekapan riwayat barang habis untuk pengajuan restock

* **Input:**
  * karyawan membuka menu "Rekapan riwayat Barang Habis"
  * data stock bahan baku dari sistem : nama barang, stock saat ini, batas habis, tanggal, dan waktu habis.
  * karyawan menekan tombol Send pada WhatsApp

* **Processing:**
 1. sistem menerima permintaan membuka menu "Riwayat barang habis".
 2. sistem mengecek apakah ada barang habis.
 3. sistem memilih bahan baku yang statusnya sudah mencapai batas habis.
 4. sistem mengurutkan bahan baku mana yg habis duluan berdasarkan waktunya
 5. sistem menyusun rekapan menjadi teks yang rapi(nomor, nama barang, tanggal dan waktu habis)
 6. sistem menyalin teks ke clipboard.
 7. kasir menekan Send pada WhatsApp untuk mengirim pesan.

* **Output:**
  * daftar barang habis ( nama barang + tanggal dan waktu habis ) tertulis di layar.
  * teks rekapan siap di kirim melalui "WhatsAap".
   
* **Storage:**
  * menyimpan data barang mana yang habis, waktu dan tanggal barang yang habis, data di simpan di CSV

* **Control (Error Handling):**
  * nama barang tidak boleh kosong
  * waktu habis harus menggunakan format tanggal dan jam yang benar 
  * jumlah stock harus angka dan tidak kurang dari 0
  * sistem menyimpan data barang habis (nama barang, tanggal, dan jam ) jika datanya lengkap.


* **Fitur Fungsional Utama:** Laporan dan Rekapitulasi Harian Laundry Que.
* **Input:**
  * Karyawan membuka menu "Laporan dan Rekapitulasi"
  * Data transaksi harian. 
  * Karyawan menekan tombol Send pada WhatsApp

* **Processing:**
 1. Sistem mengambil data transaksi lunas hari ini.
 2. Sistem menghitung total pemdapatan hari ini.
 3. Sistem menghitung jumlah per layanan.
 4. Sistem menghitung total per metode pembayaran.
 5. Sistem menyiapkan pesan yang siap di kirim ke WhatsApp Admin
 6. Kasir menekan Send pada WhatsApp untuk mengirimkan ke Admin.

* **Output:**
  * Laporan rekapitulasi transaksi hari ini.
  * Teks rekapan siap di kirim melalui "WhatsAap"
   
* **Storage:**
  * Menyimpan data transaksi lunas, total pendapatan, jumlah layanan yang diambil, metode di file CSV.

* **Control (Error Handling):**
  * Transaksi lunas hari ini.
  * Informasi bila belum ada transaksi.
  * No.telpon admin harus angka dan di awali 26XXXXXXXXXXXX.
  * Konfirmasi sebelum membuka WhatsApp.
   
---

#### 4. DIAGRAM ALIR (FLOWCHART) LOGIKA PROGRAM
*Petunjuk: Gambarkan diagram alir terstruktur menggunakan simbol standar (Persegi Panjang = Proses, Belah Ketupat = Keputusan IF-ELSE, Jajar Genjang = Input/Output, Oval = Start/End).*

[Diagram Flowchart Pengiriman Nota Otomatis] ([image](https://github.com/2600016002-alt/PBL-2026-LaundryQue/blob/b4ed822768cb4f7a1b62e414e9a87bc0b41ee595/starter-pack/assets/BPMN%20duplikat%20spintract%20revisi.png))

---

#### 5. PSEUDOCODE TERSTRUKTUR (INDEPENDEN TEKNOLOGI)
Tuliskan kode semu terstruktur (pseudocode) untuk modul logika utama solusi Anda:

text
```
ALGORITMA Pengiriman_Nota_Laundry_Que

KAMUS BAHASA
    nama                      : STRING
    no_telepon                : STRING
    pelanggan_terdaftar       : BOOLEAN
    layanan                   : INTEGER
    pembayaran                : STRING
    harga                     : INTEGER
    total_bayar               : INTEGER
    status_lunas              : BOOLEAN

ALUR LOGIKA:
def proses_nota_laundryque():
    nama = input("Nama: ")
    no_hp = input("No. HP ")

  # Sistem Python
   if pelanggan_terdaftar(no_hp):
       pelanggan = ambil_data_pelanggan(no_hp)
   else:
       pelanggan = simpan_pelanggan_baru(nama, no_hp)

  # Kasir Pilih Layanan
  layanan, harga = None, 0
  while layanan is None:
      if tanya("Pilih Cuci & Kering?"):
          layanan, harga = "Cuci dan Keringkan", 20000
      elif tanya("Pilih Cuci?"):
          layanan, harga = "Cuci", 10000
      elif tanya("Pilih Kering?"):
          layanan, harga = "keringkan", 10000
      # else: pilih ulang

total = hitung_total(harga)

metode = input("Metode Pembayaran (Cash/QRIS): ")
if metode == "Cash":
    konfirmasi_cash(total)
elif metode == "QRIS":
    konfirmasi_qris(total)
status = "Lunas" hanya di isi bila pembayaran sudah terkonfirmasi.

transaksi = simpan_transaksi(pelanggan, layanan, total, metode, status)
nota = buat_nota(transaksi)

# Klik tombol kirim WhatsApp
pesan = siapkan_pesan_wa(nota)
kirim_pesan(pesan, no_hp)
#Pelanggan: nota diterima selesai

ALGORITMA Rekapan_riwayat_barang_habis

KAMUS BAHASA
    nama_barang               : STRING
    total_barang              : INTEGER
    waktu_habis               : INTEGER
    stok_saat_ini             : STRING
    tanggal                   : INTEGER
     
FUNGSI parse_waktu(nilai):
    if nilai == NULL ATAU TRIM(STRING(nilai)) == "":
        KEMBALIKAN NULL

    FORMAT_VALID = ["YYYY-MM-DD HH:MM:SS", "YYYY-MM-DD HH:MM", "DD/MM/YYYY HH:MM"]
    sekarang = WAKTU_SEKARANG()
    teks = TRIM(STRING(nilai))

    UNTUK SETIAP fmt DI FORMAT_VALID:
        if COCOK_FORMAT(teks, fmt):
            hasil = KONVERSI_STRING_KE_DATETIME(teks, fmt)
            if hasil > sekarang:
                KEMBALIKAN NULL
            KEMBALIKAN hasil
        else:
            LANJUTKAN

    KEMBALIKAN NULL


PROSEDUR muat_dan_rekam_riwayat_barang_habis(data_stok, riwayat_db):

    if data_stok == NULL ATAU data_stok KOSONG:
        TAMPILKAN "Belum ada riwayat barang habis."
        KEMBALIKAN ""

    barang_habis = []
    nama_tercatat = HIMPUNAN_KOSONG()

    UNTUK SETIAP item DI data_stok:
        if item["nama"] == NULL:
            LANJUTKAN

        nama   = TRIM(STRING(item["nama"]))
        stok   = item["stok"]
        batas  = item["batas_habis"]
        status = item["status"]
        waktu  = parse_waktu(item["waktu_habis"])

        if nama == "":
            LANJUTKAN
        elif stok BUKAN ANGKA ATAU stok < 0:
            LANJUTKAN
        elif batas BUKAN ANGKA ATAU batas < 0:
            LANJUTKAN
        elif status != "HABIS" ATAU stok > batas:
            LANJUTKAN

        if LOWER(nama) TIDAK ADA DI nama_tercatat:
            TAMBAHKAN LOWER(nama) KE nama_tercatat
            TAMBAHKAN {nama: nama, waktu_habis: waktu} KE barang_habis

        if waktu != NULL:
            record = {
                nama: nama,
                tanggal: FORMAT_TANGGAL(waktu, "YYYY-MM-DD"),
                jam: FORMAT_JAM(waktu, "HH:MM:SS")
            }
            if record TIDAK ADA DI riwayat_db:
                TAMBAHKAN record KE riwayat_db

    if barang_habis KOSONG:
        TAMPILKAN "Belum ada riwayat barang habis."
        KEMBALIKAN ""
        
    URUTKAN barang_habis BERDASARKAN:
        1. (waktu_habis == NULL) ASC
        2. waktu_habis ASC
        3. LOWER(nama) ASC

    baris_rekapan = ["LAPORAN RESTOCK"]
    nomor = 1
    UNTUK SETIAP b DI barang_habis:
        if b.waktu_habis != NULL:
            teks_waktu = FORMAT_DATETIME(b.waktu_habis, "DD/MM/YYYY HH:MM")
        else:
            teks_waktu = "waktu tidak tercatat"

        TAMPILKAN "- " + b.nama + " (" + teks_waktu + ")"
        TAMBAHKAN nomor + ". " + b.nama + " - " + teks_waktu KE baris_rekapan
        nomor = nomor + 1

    teks_rekapan = GABUNGKAN(baris_rekapan, "\n")
    TAMPILKAN teks_rekapan

    KEMBALIKAN teks_rekapan


PROSEDUR saat_tombol_salin_ditekan(teks_rekapan):
    if teks_rekapan KOSONG:
        KELUAR

    if SALIN_KE_CLIPBOARD(teks_rekapan) == BERHASIL:
        TAMPILKAN "Rekapan berhasil disalin."
    else:
        TAMPILKAN "Gagal salin otomatis, salin manual:"
        TAMPILKAN teks_rekapan


SELESAI

---

### CHECKLIST REFLEKSI & PENGESAHAN WS07

- [x] Arsitektur 4 lapisan SI telah terdefinisi konsisten.
- [x] Tabel IPO mencakup kriteria Storage dan Control (penanganan eror).
- [x] Flowchart menggambarkan logika percabangan (IF-ELSE) dan perulangan (Loops) tanpa infinite loop.
- [x] Pseudocode terstruktur dengan rapi dan independen terhadap bahasa pemrograman.
- [x] Form TPL-07 (AI Usage Disclosure & Verification Note) telah dilampirkan.

**Tanggal Pengesahan:** 11/11/2026  
**Tanda Tangan Phase Lead 4 (Design):** *[image](https://github.com/2600016002-alt/PBL-2026-LaundryQue/blob/main/starter-pack/assets/ttd%20laila.png)*  
**Tanda Tangan Dosen Pembimbing / Coach:** ____________________
