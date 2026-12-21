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
 * sistem menerima permintaan membuka menu "Riwayat barang habis".
 * sistem mengecek apakah ada barang habis.
 * sistem memilih bahan baku yang statusnya sudah mencapai batas habis.
 * sistem mengurutkan bahan baku mana yg habis duluan berdasarkan waktunya
 * sistem menyusun rekapan menjadi teks yang rapi(nomor, nama barang, waktu habis)
 * sistem menyalin teks ke clipboard, saat tombol "Salin" ditekan.

* **Output:**
 * daftar barang habis ( nama + waktu habis ) tertulis di layar.
 * teks rekapan siap di tempel ke "WhatsAap".
 * muncul notifikasi "Rekapan berhasil disalin".

* **Storage:**
 * menyimpan data barang mana yang habis, waktu dan tanggal barang yang habis, data di simpan di database sistem

* **Control (Error Handling):**
 * nama barang tidak boleh kosong
 * waktu habis tidak menggunakan format tanggal dan jam yang benar 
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
       pelanggan = ambil_data_-pelanggan(no_hp)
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

ALGORITMA Rekapan riwayat barang habis untuk pengajuan restock

KAMUS BAHASA
    nama_barang               : STRING
    pelanggan_terdaftar       : BOOLEAN
    layanan                   : INTEGER
    pembayaran                : STRING
    harga                     : INTEGER
    total_bayar               : INTEGER
    status_lunas              : BOOLEAN
    
INPUT: karyawan membuka menu 
MULAI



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
