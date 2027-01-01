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
[Diagram Flowchart Rekapitulasi Harian] ([image](https://github.com/2600016002-alt/PBL-2026-LaundryQue/blob/131ebecd851c1e14141e3cfe967d9cc71406f565/starter-pack/assets/flowchart%20rekapitulasi%20barang.png))
[Diagram Flowchart Restock Barang] ([image](https://github.com/2600016002-alt/PBL-2026-LaundryQue/blob/f4af46e3ce4d70bd5d4dba5972d1f664c69eefd5/starter-pack/assets/flowchart%20restock%20barang.png))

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

ALGORITMA
    // Data pelanggan
    INPUT nama, no_telepon

    IF pelanggan_terdaftar(no_telepon) THEN
        pelanggan ← ambil_data_pelanggan(no_telepon)
    ELSE
        pelanggan ← simpan_pelanggan_baru(nama, no_telepon)
    ENDIF

    // Kasir memilih layanan
    layanan ← ""
    harga ← 0
    WHILE layanan = "" DO
        OUTPUT "Pilih Cuci & Kering? (y/n)"
        INPUT pilihan
        IF pilihan = 'y' THEN
            layanan ← "Cuci dan Keringkan"
            harga ← 20000
        ELSE
            OUTPUT "Pilih Cuci? (y/n)"
            INPUT pilihan
            IF pilihan = 'y' THEN
                layanan ← "Cuci"
                harga ← 10000
            ELSE
                OUTPUT "Pilih Kering? (y/n)"
                INPUT pilihan
                IF pilihan = 'y' THEN
                    layanan ← "Keringkan"
                    harga ← 10000
                ENDIF
            ENDIF
        ENDIF
    ENDWHILE

    total_bayar ← hitung_total(harga)

    // Pembayaran
    REPEAT
        INPUT metode_pembayaran
    UNTIL metode_pembayaran = "Cash" OR metode_pembayaran = "QRIS"

    status_lunas ← FALSE
    WHILE NOT status_lunas DO
        OUTPUT "Pembayaran ", total_bayar, " sudah diterima? (y/n)"
        INPUT konfirmasi
        IF konfirmasi = 'y' THEN
            status_lunas ← TRUE
        ENDIF
    ENDWHILE

    // Transaksi dan nota
    transaksi ← simpan_transaksi(pelanggan, layanan, total_bayar,
                                 metode_pembayaran, status_lunas)
    nota ← buat_nota(transaksi)

    // Tombol kirim WhatsApp ditekan
    pesan ← siapkan_pesan_wa(nota)
    kirim_pesan(pesan, no_telepon)

ALGORITMA Rekapan_riwayat_barang_habis

KAMUS BAHASA
    nama_barang               : STRING
    total_barang              : INTEGER
    waktu_habis               : INTEGER
    stok_saat_ini             : STRING
    tanggal                   : DATE
     
ALGORITMA Rekapan_riwayat_barang_habis

MULAI
   INPUT pilihan_menu, data_stok
    barang_habis ← kosong

    FOR EACH b IN data_stok DO
        IF b.stok ≤ b.batas_habis THEN
            tambahkan b ke barang_habis
        ENDIF
    ENDFOR

    IF barang_habis = kosong THEN
        OUTPUT "Tidak ada barang yang habis"
    ELSE
        urutkan barang_habis berdasarkan waktu_habis    // paling lama dulu

        teks_rekap ← "Rekap Barang Habis"
        nomor ← 1
        FOR EACH b IN barang_habis DO
            tambahkan (nomor, b.nama, b.waktu_habis) ke teks_rekap
            nomor ← nomor + 1
        ENDFOR

        OUTPUT teks_rekap
        salin_ke_clipboard(teks_rekap)
        // Kasir menempel teks di WhatsApp, lalu menekan Send
    ENDIF
SELESAI

ALGORITMA RekapHarian
KAMUS BAHASA
        tanggal              : DATE
        layanan              : STRING       
        total                : INTEGER      
        metode               : STRING       
        status               : STRING 
MULAI
ALGORITMA
    INPUT pilihan_menu, data_transaksi
    hari_ini ← tanggal_sekarang()

    jumlah_transaksi ← 0
    omzet ← 0
    jumlah_layanan ← kosong
    total_metode ← kosong

    FOR EACH t IN data_transaksi DO
        IF t.status = "Lunas" AND t.tanggal = hari_ini THEN
            jumlah_transaksi ← jumlah_transaksi + 1
            omzet ← omzet + t.total
            jumlah_layanan[t.layanan] ← jumlah_layanan[t.layanan] + 1
            total_metode[t.metode] ← total_metode[t.metode] + t.total
        ENDIF
    ENDFOR

    OUTPUT jumlah_transaksi, omzet, jumlah_layanan, total_metode

    INPUT konfirmasi
    IF konfirmasi = 'y' THEN
        laporan ← susun_laporan(jumlah_transaksi, omzet,
                                jumlah_layanan, total_metode)
        siapkan_pesan_wa_admin(laporan)
    ENDIF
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
