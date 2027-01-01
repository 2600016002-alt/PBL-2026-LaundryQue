# WORKBOOK: LEMBAR KERJA MAHASISWA WS05
## Formulasi Kebutuhan Fungsional: User Story & Acceptance Criteria

* **Mata Kuliah:** Konsep Sistem Informasi (KSI)
* **Kerangka Kerja:** Project-Based Learning (PBL) Level 1
* **Fase Learning Spine:** Fase 3 — Define (Minggu 3)
* **Sub-CPMK / SFIA:** S-01.1 (Intermediate - Problem Framing) & S-03.1 (Intermediate - Pemetaan SI) | SFIA BUSA L1, REQM L2
* **Keterkaitan Deliverable:** Bahan Utama Deliverable D2 (System & Solution Design - TPL-02)

---

## 1. Identifikasi Kelompok & Rotasi Kepemimpinan

* **Nama Kelompok:** Bugenvil
* **Objek UMKM Mitra:** Laundry Que
* **Phase Lead 3 (Define):** Atiqah Subandono 2600016026 (Mahasiswa C)
* **Anggota Tim:**
  * Lailatul Fitriyah (2600016001)
  * Davina Walasyah (2600016002)
  * Zaskia Azwa Mutmainah (2600016018)
  * Arselly Tri Kurniasari (2600016043)

---

## 2. Landasan Konseptual: Analisis Sistem "What" vs "How"

Dalam tahap *Systems Analysis*, fokus utama tim adalah menentukan **APA (What)** yang dibutuhkan pengguna bisnis untuk memecahkan masalahnya, BUKAN **BAGAIMANA (How)** sistem dibangun secara teknis (Marakas & O'Brien, 2013).

* **User Story** merepresentasikan kebutuhan fungsional dari sudut pandang pengguna bisnis dengan pola:
  > *Sebagai Karyawan Laundry Que, saya ingin sistem secara otomatis membuat draft struk belanjaan dan riwayat barang. Saya tinggal menyalin dan mengirimkan ke WhatsApp, sehingga dapat memangkas waktu dan lebih efisien.*
* **Acceptance Criteria (Given-When-Then)** mendefinisikan batas kondisi kapan sebuah fitur dinyatakan selesai dan memenuhi syarat penerimaan pengguna (Rainer et al., 2021).

---

## 3. Workspace A: Formulasi User Story Fungsional

Petakan minimal 3 User Story Utama yang langsung menjawab akar masalah pada D1 / WS04:

### User Story 1 (Fitur Nota Kasir / Input)
* **Sebagai (As a):** Karyawan/kasir Laundry Que
* **Saya ingin (I want to):** Setelah membayar, sistem secara otomatis membuat draft struk belanjaan, sehingga saya hanya perlu menyalin dan mengirimkan ke WhatsApp pelanggan.
* **Sehingga (So that):** Tidak perlu membuat struk secara manual, hanya perlu menyalin lalu mengirimkan saja.

### User Story 2 (Fitur Manajemen Stok / Data)
* **Sebagai (As a):** Karyawan/kasir Laundry Que
* **Saya ingin (I want to):** Mengirim data riwayat barang yang sudah habis, untuk meminta pengisian ulang bahan baku (air, gas, sabun, pewangi, dll) kepada admin.
* **Sehingga (So that):** Pengajuan restock teratur dan tidak lagi bergantung pada pencatatan manual.

### User Story 3 (Fitur Pelaporan / Informasi)
* **Sebagai (As a):** Karyawan/kasir Laundry Que
* **Saya ingin (I want to):** Jika semua mesin sedang penuh, kasir langsung menginformasikan estimasi: *"Saat ini semua mesin penuh, cucian Kakak baru bisa masuk mesin sekitar jam 14.00. Apakah setuju kami proses langsung nanti?"*
* **Sehingga (So that):** Memangkas waktu tunggu dan tidak membuat laundry penuh dengan antrian manusia ataupun antrian baju yang menumpuk.

---

## 4. Workspace B: Acceptance Criteria Berbasis Skenario (Given-When-Then)

Susun kriteria penerimaan terstruktur untuk User Story (mencakup Skenario Sukses dan Skenario Penanganan Error):

### Skenario 1A: Transaksi Penjualan Berhasil (Happy Path)
* **Diberikan (Given):** Pelanggan datang membawa baju lalu kasir memasukkan data pesanan pelanggan (nama, jenis layanan, dan nomor pelanggan). Setelah pelanggan membayar dan transaksi lunas, sistem akan membuat draft struk belanjaan.
* **Ketika (When):** Setelah pembayaran masuk dan transaksi terdeteksi lunas,Kasir menkonfirmasi pembayaran dengan mengetik "y/n" (yes or no) pada sistem.
* **Maka (Then):** Sistem secara otomatis menghasilkan draft kode python berisi rincian struk belanjaan yang siap disalin untuk dikirimkan ke WhatsApp pelanggan.

### Skenario 1B: Pembayaran Belum Dikonfirmasi / Pending (Exception Path)
* **Diberikan (Given):** Kasir berada di halaman pembayaran, tetapi ada kolom wajib yang kosong (misalnya nomor WhatsApp pelanggan) atau status pembayaran masih pending.
* **Ketika (When):** Kasir menkonfirmasi pembayaran dengan mengetik "y/n" (yes atau tidak) pada sistem.
* **Maka (Then):** Sistem membatalkan pembuatan draft struk dan menampilkan pesan peringatan agar kasir melengkapi data atau menyelesaikan konfirmasi pembayaran terlebih dahulu.

### Skenario 2A: Laporan Restock Berhasil (Happy Path)
* **Diberikan (Given):** Kasir yang berjaga pada shift terakhir (shift 3) mengecek catatan penggunaan bahan baku laundry (air, gas, sabun, pewangi, dll) di dalam sistem dan status beberapa bahan baku sudah mencapai batas habis.
* **Ketika (When):** Karyawan membuka menu "Riwayat Barang Habis" dan membuka WhatsApp admin lalu tekan "send" hasil rekapan yang ditampilkan sistem.
* **Maka (Then):** Sistem menampilkan daftar rekapan riwayat barang yang telah habis (lengkap dengan nama barang dan waktu habisnya) dalam format yang rapi sehingga karyawan bisa langsung mengirimkannya secara manual ke WhatsApp Admin.

### Skenario 2B: Formulir Restock Kosong / Belum Memilih Barang (Exception Path)
* **Diberikan (Given):** Seluruh stok bahan baku laundry di dalam sistem masih tersedia dan belum ada catatan barang yang habis.
* **Ketika (When):** Karyawan membuka menu restock untuk mengambil rekapan pengajuan restock namun mengurungkan niat dan membatalkan pengambilan rekapan restock.
* **Maka (Then):** Sistem menampilkan pesan informasi "Gagal memuat kembali ke menu" sehingga tidak ada data rekapan yang bisa disalin atau dikirimkan ke WhatsApp Admin.

### Skenario 3A: Pelanggan Datang Sesuai Estimasi Waktu (Happy Path)
* **Diberikan (Given):** Seluruh tabung mesin cuci sedang penuh saat pelanggan datang menitipkan cucian, dan kasir menginput pesanan ke dalam sistem.
* **Ketika (When):** Tabung mesin cuci sudah kosong dan siap untuk digunakan pelanggan selanjutnya.
* **Maka (Then):** Pelanggan datang tepat waktu, sehingga saat mesin kosong pelanggan tinggal memasukkan pakaian tanpa perlu menunggu atau bertanya kepada karyawan. Dan karyawan tidak perlu menelpon pelanggan satu persatu.

### Skenario 3B: Pelanggan Menolak Estimasi Waktu (Exception Path)
* **Diberikan (Given):** Seluruh tabung mesin cuci sedang penuh dan kasir mencoba memberi tahu estimasi waktu kepada pelanggan.
* **Ketika (When):** Pelanggan menolak estimasi waktu tersebut dan memilih tidak menyetujui antrian.
* **Maka (Then):** Kasir tidak memasukkan data pelanggan ke sistem dan memberikan opsi kepada pelanggan untuk membatalkan transaksi atau mengalihkan pesanan ke lain waktu.

---

## 5. Workspace C: Catatan Validasi Kebutuhan dengan Mitra (Field Confirmation)

* **Tanggal Validasi:** `____________________`
* **Narahubung Mitra:** `____________________` (Pemilik / Staf Kasir)
* **Hasil Konfirmasi User Story:**
  * [ ] Seluruh User Story disetujui mitra
  * [ ] Terdapat penyesuaian/revisi kebutuhan *(Tuliskan revisi jika ada):*

---

## 6. Verifikasi Integritas AI (TPL-07) & Pengesahan

* **Penggunaan AI Co-pilot:**
  Apakah tim menggunakan AI untuk membantu merumuskan skenario Given-When-Then?
  * [ ] Ya
  * [ ] Tidak
  *(Jika Ya, wajib melampirkan formulir TPL-07: AI Usage Disclosure & Verification Note).*

### Tanda Tangan Tim & Pengesahan Dosen:
* **Phase Lead 3:** `_______________________` (Tanggal: `__________`)
* **Dosen Coach:** `_______________________` (Tanggal: `__________`) | [ ] Approved
