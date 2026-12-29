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
* **Judul Solusi SI:** Pembuatan dan pengiriman Nota ke Pelanggan dan rekapitulasi laundry
* **Phase Lead 4 (Design):** Lailatul Fitriyah

---

#### 2. PEMETAAN ARSITEKTUR 4 LAPISAN SI (M05)
Petakan solusi Anda ke dalam 4 lapisan arsitektur terintegrasi:

| Lapisan Arsitektur | Komponen Solusi Tim | Keterangan & Batasan |
| :--- | :--- | :--- |
| **1. Process Layer** *(Alur Kerja To-Be)* | 1.Kasir memasukkan data transaksi pelanggan ke sistem Phyton. 2.Sistem menghitung total pembayaran secara otomatis. 3. mengirim nota ke pelanggan. 4.| Alur transaksi kasir To-Be lebih efisien dibandingkan As-Is karena mengurangi pencatatan manual. |
| **2. Data Layer** *(Struktur Data Logis)* | 1. Tabel Data Pelanggan. 2. Tabel Transaksi. 3. Tabel Nota Pembayaran. | Entitas data disimpan dalam sistem Phyton dan saling berkaitan sesuai kebutuhan operasional Laundry Que. |
| **3. Application Layer** *(Modul Program)* | 1. Phyton sebagai aplikasi utama. 2. Form input transaksi. 3. Rumus otomatis untuk menghitung total pembayaran. 4. Template nota pembayaran. | Modul utama: Input transaksi, hitung total/diskon, pembuatan nota |
| **4. Infrastructure Layer** *(Perangkat Fisik)* |1. Laptop atau komputer kasir. 2. Smartphone karyawan. 3. Koneksi internet Wi-Fi atau data seluler. 4. sistem Phyton. 5. Sistem operasi Windows atau Android. | Hardware: Smartphone POS; Net: Wi-Fi/4G; OS: Windows/Android. |

---

#### 3. SPESIFIKASI IPO (INPUT - PROCESSING - OUTPUT - STORAGE - CONTROL)
* **Fitur Fungsional Utama:** Pengiriman Nota Laundry Que

* **Input:**
  * Nama pelanggan
  * no.telpon pelanggan
  * jumlah tabung yang di pakai
  * jenis layanan: * cuci dan kering : Rp20000
                   * cuci : Rp10000
                   * keringkan : Rp10000
  * metode pembayaran : * Qris
                        * Cash
  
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
  * Status pembayaran (lunas atau belum lunas)
  * Nota teransaksi yang dikirim otomatis melalui WhatsApp pelanggan.

* **Storage:**
  * Menyimpan data pelanggan , jenis layanan, dan pembayaran di Google Sheets.

* **Control (Error Handling):**
  * memastikan nama pelanggan den nomor telpon tidak kosong
  * membastikan nomor telpon di isi dengan format yang benar
  * memastikan jumlah tabung yang di gunakan lebih dari 0
  * memastikan jumlah layanan sudah dipilih
  * sistem menghitung ulang total pembayaran berdasarkan jumlah tabung dan harga layanan,


* **Fitur Fungsional Utama:** Rekapan riwayat barang habis untuk pengajuan restock

* **Input:**
  * karyawan membuka menu "Rekapan riwayat Barang Habis"
  * data stock bahan baku dari sistem : nama barang, stock saat ini, batas habis, status 
  * karyawan menekan tombol "salin"

* **Prosessing:**
 1. sistem menerima permintaan membuka menu "Riwayat barang habis".
 2. sistem mengecek apakah ada barang habis.
 3. sistem memilih bahan baku yang statusnya sudah mencapai batas habis.
 4. sistem mengurutkan bahan baku mana yg habis duluan berdasarkan waktunya
 5. sistem menyusun rekapan menjadi teks yang rapi(nomor, nama barang, waktu habis)
 6. sistem menyalin teks ke clipboard, saat tombol "Salin" ditekan.

* **Output:**
 * daftar barang habis ( nama + waktu habis ) tertulis di layar.
 * teks rekapan siap di tempel ke "WhatsAap".
 * muncul notifikasi "Rekapan berhasil disalin".

* **Storage:**
 * menyimpan data barang mana yang habis, waktu dan tanggal barang yang habis, data di simpan di database sistem

* **Control (Error Handling):**
 * nama barang tidak boleh kosong
 * waktu habis harus menggunakan format tanggal dan jam yang benar 
 * jumlah stock harus angka dan tidak kurang dari 0
 * sistem menyimpan data barang habis (nama barang, tanggal, dan jam ) jika datanya lengkap.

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
status = "Lunas"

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
