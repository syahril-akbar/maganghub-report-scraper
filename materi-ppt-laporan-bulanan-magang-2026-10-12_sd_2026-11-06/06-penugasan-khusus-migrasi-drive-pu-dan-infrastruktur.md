# Penugasan Khusus: Migrasi OneDrive ke Drive PU & Backup Email M365

## Matriks Kontribusi Strategis & Penguatan Infrastruktur Kedinasan
| Rumpun Penugasan | Lingkup / Sistem Terkait | Uraian Aktivitas & Konfigurasi Teknis | Output & Dampak Nyata bagi Balai |
| :--- | :--- | :--- | :--- |
| **Migrasi Cloud Drive PU** | Portal Kolaborasi (`kolaborasi.pu.go.id`), Drive PU (`drive.pu.go.id`), & Nextcloud Desktop | Penyusunan *Panduan Pindahkan File OneDrive ke Drive PU (v1.1)* & pendampingan pegawai melalui **Cara A (Browser, <5 GB)** serta **Cara B (Nextcloud Desktop, data besar)** dengan fitur *Virtual Files*, *Always keep on this device*, dan *Free up space*. | Kedaulatan arsip kerja pegawai di server kementerian (kuota 10 GB/pegawai) terjamin dengan centang hijau sinkronisasi tanpa memenuhi memori laptop. |
| **Backup Email M365** | Microsoft 365 (`@pu.go.id`) & Mozilla Thunderbird | Penyusunan *Panduan Backup Email Microsoft 365 ke Laptop dengan Thunderbird (v1.1)* & pendampingan konfigurasi manual **IMAP (`outlook.office365.com:993`, SSL/TLS, OAuth2)** & **SMTP (`smtp.office365.com:587`, STARTTLS, OAuth2)**, *Subscribe* folder, fitur **Salin Ke** `Folder Lokal/backup mail`, hingga salin `Local Folders` ke flashdisk. | Seluruh kotak masuk, pesan terkirim, dan arsip surel kedinasan tersimpan utuh secara luring (*offline*) beserta cadangan fisik kedua sebelum masa lisensi M365 berakhir. |
| **Operasional & Keandalan** | Multimedia Balai, Server Fisik, & Web Security | Operator teknis multimedia pelatihan/evaluasi MagangHub, konfigurasi *autostart power recovery* (BIOS & OS), pertahanan biner anti-RCE, sanitasi anti-XSS, dan 275+ automated tests. | Acara kedinasan berjalan lancar, server balai pulih mandiri pasca pemadaman listrik, dan keamanan aplikasi terjamin 100%. |

## Uraian Teknis Panduan & Pendampingan Pegawai

### 1. Migrasi File Kerja OneDrive ke Drive PU (`drive.pu.go.id`)
- **Persiapan Folder `OneDrive-PUPR`:** Memastikan akun Microsoft 365 (`@pu.go.id`) tersinkron di File Explorer sebelum pemindahan dilakukan menggunakan metode **Salin (Copy-Paste)** agar berkas asli di OneDrive tetap aman selama verifikasi.
- **Dua Metode Pemindahan Sesuai Kapasitas:**
  - **Cara A — Lewat Browser (`< 5 GB`):** Akses SSO via `kolaborasi.pu.go.id` -> menu Drive -> `+ Baru` -> `Upload folders` / `Unggah berkas` tanpa instalasi aplikasi tambahan.
  - **Cara B — Lewat Aplikasi Nextcloud Desktop (Data Besar / Banyak Folder, Lanjut Otomatis):** Login SSO di browser lebih dulu, hubungkan server `https://drive.pu.go.id` menggunakan metode **Copy link** (menghindari nyasar ke browser default yang belum login SSO), aktifkan **Virtual files**, unduh berkas OneDrive via *Always keep on this device*, salin ke folder Nextcloud hingga berstatus **centang hijau**, lalu jalankan **Free up space** untuk mengosongkan kembali ruang penyimpanan laptop.

### 2. Pencadangan Email Microsoft 365 ke Laptop via Mozilla Thunderbird
- **Konfigurasi Server Manual (`EDIT KONFIGURASI`):** Mengabaikan deteksi otomatis (`mail.pu.go.id`) dan menyetel server masuk **IMAP `outlook.office365.com` (Port 993, SSL/TLS, OAuth2)** serta server keluar **SMTP `smtp.office365.com` (Port 587, STARTTLS, OAuth2)**, dilanjutkan fitur **Berlangganan (Subscribe)** agar seluruh folder (*Terkirim*, *Archive*, dan folder kustom) tampil lengkap.
- **Penyalinan Aman ke Folder Lokal & Cadangan Eksternal:** Membuat struktur `Folder Lokal -> backup mail` beserta subfolder (*kotak masuk*, *terkirim*, *archive*), menyalin pesan menggunakan aksi **Salin Ke** (bukan *Pindahkan Ke*), mencocokkan kesamaan jumlah pesan, lalu menyalin direktori profil `Mail\Local Folders` (`backup mail.sbd`) ke flashdisk/hard disk eksternal sebagai cadangan kedua yang dapat dibaca tanpa internet.

### 3. Dukungan Operasional Multimedia & Penguatan Keandalan Server Balai
- **Fasilitasi Kegiatan & Pemulihan Mandiri Server:** Mendukung operasional audio-visual dan jaringan pada kegiatan pelatihan balai, menyetel *autostart power recovery* BIOS/OS pada server fisik, serta mengawal stabilitas keamanan portal melalui 275 pengujian otomatis.

> **Slot foto dokumentasi:** Foto pendampingan migrasi Drive PU di meja kerja pegawai Seksi Penyelenggaraan, dokumentasi operator teknis pembukaan pelatihan, dan terminal verifikasi kelulusan 275 automated tests.

---

**Catatan presenter:**
"Bapak, Ibu, dan rekan-rekan pengembang sekalian yang saya hormati, sebagai penutup dari laporan periode ketiga ini, perkenankan saya menyampaikan laporan Penugasan Khusus dan Kontribusi Strategis di luar pengembangan perangkat lunak utama.

Aktivitas ini kami bagi ke dalam tiga pilar kontribusi nyata:

Pilar pertama adalah Pendampingan Migrasi Data Cloud ke Drive PU dan Pencadangan Email Kedinasan. Sejalan dengan kebijakan migrasi kementerian dari OneDrive ke Drive PU berbasis Nextcloud, saya mendampingi para pegawai—khususnya pada Seksi Penyelenggaraan Balai—dalam memindahkan berkas kerja mereka. Tantangan teknis utamanya adalah keterbatasan kapasitas penyimpanan lokal pada laptop pegawai. Kendala ini kami selesaikan dengan mengonfigurasi fitur Virtual Files pada Nextcloud Desktop dan menjalankan prosedur Free up space, sehingga data puluhan gigabyte tetap dapat diakses tanpa memenuhi memori penyimpanan lokal. Bersamaan dengan itu, kami juga mendampingi pencadangan arsip email kedinasan ke Mozilla Thunderbird secara bertahap agar tidak membebani kapasitas bandwidth internet kantor.

Pilar kedua adalah Peran sebagai Operator Teknis Multimedia dan Kegiatan Kedinasan. Saya bertugas memfasilitasi kelancaran sarana audio visual, proyektor, koneksi jaringan, dan alur materi pada Pembukaan Pelatihan Pemeriksaan Kerusakan Bangunan Gedung serta sesi evaluasi MagangHub Batch 2. Seluruh rangkaian kegiatan berjalan tertib, tepat waktu, dan tanpa kendala transmisi media.

Pilar ketiga adalah Penguatan Keandalan Server Fisik dan Pertahanan Keamanan Aplikasi. Untuk mengantisipasi gangguan operasional akibat pemadaman listrik di gedung kantor, saya menyetel instruksi daya BIOS dan skrip autostart pada sistem operasi lokal server balai. Ketika pasokan listrik kembali menyala, seluruh service web dan basis data dapat langsung pulih secara otomatis tanpa memerlukan intervensi manual staf IT. Di sisi keamanan aplikasi, kami menerapkan pertahanan berlapis mulai dari sanitasi anti-XSS, isolasi CSS stacking context, hingga validasi berkas biner, yang keseluruhannya telah teruji dan lolos 100% pada 275 pengujian fitur otomatis.

Demikian pemaparan Laporan Bulanan Magang Periode ke-3 ini saya sampaikan. Seluruh modul, kode sumber, dan dokumentasi telah terintegrasi dengan baik untuk mendukung kemandirian teknologi Balai BPSDM PU Wilayah VIII Makassar.

Waktu selanjutnya saya kembalikan kepada forum untuk sesi diskusi dan tanya jawab teknis. Terima kasih."
