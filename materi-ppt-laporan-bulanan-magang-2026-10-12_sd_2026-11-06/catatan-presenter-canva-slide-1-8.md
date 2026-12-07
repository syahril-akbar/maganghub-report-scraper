# Catatan Presenter (Speaker Notes) — Canva Deck `DAHaJx-9ygM`
**Judul Presentasi:** Monthly Report Maganghub Periode 3 (12 Oktober – 06 November 2026)  
**Penyaji:** Syahril Akbar — Bapekom PU Wilayah VIII Makassar  
**Tautan Desain Canva:** https://www.canva.com/design/DAHaJx-9ygM/xfs0_HeY6pQ1Jx6-zXjLzA/edit  

> **Cara Memasukkan ke Canva:**  
> *(Catatan: API Canva MCP saat ini hanya mengizinkan baca `get_presenter_notes` / read-only dan belum membuka akses tulis ke kolom Notes).*  
> 1. Buka tautan desain Canva di atas.  
> 2. Klik thumbnail halaman slide di bagian bawah (Slide 1 s.d. Slide 12).  
> 3. Klik tombol **Catatan (Notes)** di pojok kiri bawah editor Canva.  
> 4. Salin dan tempel teks pada masing-masing slide di bawah ini.

---

## SLIDE 1 — Sampul: Monthly Report Maganghub Periode 3
```text
Selamat pagi Bapak, Ibu, dan rekan-rekan sekalian yang saya hormati.

Pada kesempatan ini, izinkan saya memaparkan Laporan Bulanan Maganghub Periode ke-3, untuk rentang kegiatan 12 Oktober hingga 6 November 2026 di Balai Pengembangan Kompetensi Pekerjaan Umum Wilayah VIII Makassar.

Pada periode ketiga ini, fokus pekerjaan saya terbagi menjadi empat garis besar yang saling melengkapi:
1. Pertama, penguatan portal layanan publik dan integrasi sistem internal SiDAENG — mulai dari sistem masuk satu pintu (Single Sign-On), buku tamu digital ber-QR Code, konsol pos keamanan, statistik pengunjung, hingga pusat pengaduan Helpdesk berbasis web.
2. Kedua, pembangunan fitur otomasi notifikasi WhatsApp Gateway mandiri pada aplikasi pemantauan pelatihan PINISI 8.
3. Ketiga, penyusunan panduan teknis dan pendampingan langsung kepada pegawai terkait pemindahan berkas kerja dari OneDrive ke Drive PU serta pencadangan email dinas Microsoft 365 menggunakan Mozilla Thunderbird.
4. Keempat, dukungan administrasi penyelenggaraan pelatihan melalui penyusunan Surat Keputusan (SK) Kepala Balai untuk Pelatihan PBJP Level 1 dan Pelatihan Pemeriksaan Kerusakan Bangunan Gedung.

Mari kita masuk ke pembahasan bagian pertama pada slide berikutnya.
```

---

## SLIDE 2 — Layanan Masuk Tunggal (SSO)
```text
Bapak dan Ibu sekalian, inovasi pertama pada periode ini adalah Layanan Masuk Tunggal atau Single Sign-On (SSO).

[Penjelasan Umum / Non-Teknis]:
Sebelumnya, setiap aplikasi di lingkungan balai memiliki halaman login dan akun masing-masing, sehingga pegawai harus mengingat banyak kata sandi. Melalui layanan SSO ini, kami menerapkan konsep "Akses Satu Pintu": pegawai cukup masuk satu kali di portal utama SiDAENG, lalu dapat langsung membuka aplikasi internal lainnya tanpa perlu login berulang kali. Cara masuknya pun fleksibel—pegawai bisa mengetikkan NIP 18 digit maupun alamat email kedinasan.

[Detail Teknis Singkat]:
Di balik layar, layanan ini dibangun sebagai Identity Provider terpusat berbasis protokol standar OAuth 2.0 (Laravel Passport) dengan fitur persetujuan otomatis (first-party auto-approval) untuk aplikasi resmi balai, sinkronisasi profil dan jabatan melalui endpoint API terproteksi, serta pembatasan percobaan login (rate limiting maksimal 5 kali per menit) agar akun pegawai aman dari percobaan akses tidak sah.
```

---

## SLIDE 3 — Buku Tamu Berbasis Kode QR
```text
Selanjutnya pada Slide ke-3 adalah pembangunan ulang (rebuild) sistem Buku Tamu Berbasis Kode QR.

[Penjelasan Umum / Non-Teknis]:
Sebelumnya, buku tamu di balai memang sudah berbasis web, namun mekanisme pengisian dan rekapitulasi datanya masih menggunakan Google Form yang disimpan ke dalam Google Spreadsheet. Karena dikelola di Spreadsheet terpisah, pencarian riwayat kunjungan, pemantauan tamu yang masih aktif di kantor, serta integrasi langsung dengan petugas penerima tamu menjadi kurang praktis.
Oleh karena itu, kami melakukan rebuild penuh ke dalam sistem terpusat SiDAENG. Tamu cukup memindai kode QR pada stand akrilik di meja PPID maupun di Pos Security menggunakan ponsel, lalu mengisi data diri dan tujuan kunjungan. Begitu formulir dikirim, sistem langsung menerbitkan Kartu Visitor Online (Digital E-Pass) lengkap dengan Nomor Tiket unik dan QR Code di layar ponsel tamu yang juga bisa disimpan sebagai PDF.

[Detail Teknis Singkat]:
Dari sisi teknis dan keamanan sistem, tiket Digital E-Pass (/buku-tamu/tiket/{nomor_tiket}) ini dilengkapi pembaruan status otomatis setiap 5 detik (live polling), generator poster QR siap cetak dari panel admin, serta pengamanan unggahan foto tingkat biner (validasi struktur gambar asli untuk mencegah masuknya file berbahaya/script).
```

---

## SLIDE 4 — Digitalisasi Konsol Penerimaan Tamu
```text
Masih terhubung dengan buku tamu tadi, Slide ke-4 ini menampilkan tampilan yang digunakan oleh petugas penerima tamu di lapangan, yaitu Digitalisasi Konsol Penerimaan Tamu.

[Penjelasan Umum / Non-Teknis]:
Konsol ini digunakan baik oleh petugas keamanan di Pos Security maupun petugas layanan informasi yang berjaga di meja Lobby ruangan PPID. Setelah tamu mengisi buku tamu dan mendapatkan Kartu Visitor Online (Digital E-Pass) di ponselnya, tamu cukup menunjukkan QR Code kartu visitor online tersebut untuk diverifikasi oleh petugas. Petugas tinggal memindai (scan) QR Kartu Visitor tersebut melalui kamera perangkat atau scanner barcode, dan sistem akan otomatis mencatat tamu tersebut sudah Check-In beserta jam kedatangannya. Saat kunjungan selesai, pemindaian ulang pada kartu visitor akan otomatis mencatat status Check-Out dan menghitung total durasi kunjungan.

[Detail Teknis Singkat]:
Secara teknis, fitur pemindaian di rute /pos/scan mendukung parameter auto_action (otomatis mengubah status dari Menunggu menjadi Berkunjung/Check-In saat scan pertama, dan menjadi Selesai/Check-Out saat scan berikutnya). Konsol ini dibagi menjadi 5 tab status kerja terpusat (Di Dalam, Antrean Masuk, Selesai, Hari Ini, dan Semua Arsip) serta dirancang dengan teknologi Progressive Web App (PWA) sehingga ringan dijalankan di browser maupun dipasang ke layar tablet/komputer Pos Security dan Lobby PPID tanpa instalasi Play Store.
```

---

## SLIDE 5 — Statistik Kunjungan Website Balai
```text
Beralih ke Slide ke-5, kami menambahkan fitur Statistik Kunjungan Website Balai untuk memantau keterbukaan informasi publik.

[Penjelasan Umum / Non-Teknis]:
Fitur ini memiliki dua fungsi utama. Pertama, bagi masyarakat umum, jumlah kunjungan harian, bulanan, dan total pembaca ditampilkan secara transparan pada pita informasi di bagian bawah website. Kedua, bagi pengelola balai, tersedia halaman rekapitulasi yang bisa diunduh langsung ke format Microsoft Excel sebagai bahan laporan dan evaluasi pimpinan.

[Detail Teknis Singkat]:
Untuk menjaga privasi pengunjung sekaligus efisiensi server, pencatatan kunjungan menggunakan penyamaran alamat IP satu arah (salted SHA-256 IP hash). Dengan metode ini, sistem tetap akurat menghitung jumlah pengunjung unik harian tanpa menyimpan alamat IP mentah pengunjung, serta mengekspor file Excel secara streaming agar tidak membebani memori server.
```

---

## SLIDE 6 — Pusat Bantuan & Layanan Pengaduan
```text
Pada Slide ke-6, kami menghadirkan Pusat Bantuan dan Layanan Pengaduan (Helpdesk) berbasis web agar permohonan informasi maupun kendala layanan tercatat secara resmi di sistem balai.

[Penjelasan Umum / Non-Teknis]:
Alurnya dibuat sederhana dalam tiga langkah di website:
1. Pertama (Tiket Resmi): Setiap masyarakat atau peserta yang mengirim aduan melalui formulir web otomatis mendapatkan kode tiket unik sebagai bukti resmi.
2. Kedua (Pantau Mandiri): Pemohon tidak perlu bertanya berulang kali karena dapat mengecek sendiri status penanganan tiketnya langsung di website (apakah berstatus menunggu, sedang diproses, atau sudah selesai).
3. Ketiga (Tanggapan Web): Seluruh pesan aduan masuk ke panel admin website untuk dikelola, diperbarui statusnya, dan diberikan catatan tanggapan resmi oleh pengelola balai yang langsung tampil saat pemohon mengecek tiketnya di web.

[Detail Teknis Singkat]:
Secara teknis, modul Helpdesk berbasis web ini menerbitkan nomor tiket berformat HD-TahunBulanTanggal-Urutan, dilengkapi proteksi anti-spam (rate limiting / throttling request), pencarian tiket publik berdasarkan nomor tiket atau nomor kontak pelapor di rute /helpdesk/status, serta panel manajemen tiket terpusat di /admin/contacts (lengkap dengan fitur pencatatan tiket manual dari saluran pengaduan lain seperti telepon, tatap muka, atau media sosial).
```

---

## SLIDE 7 — WhatsApp Gateway PINISI 8
```text
Selanjutnya pada Slide ke-7, kita masuk ke aplikasi pemantauan pelatihan PINISI 8, di mana saya membangun fitur Otomasi Notifikasi WhatsApp Gateway.

[Penjelasan Umum / Non-Teknis]:
Dalam penyelenggaraan pelatihan, panitia harus mengawal banyak tahapan persiapan dan pengumuman kelas. Agar pengingat tidak terlewat dan balai tidak perlu membayar biaya sewa layanan WhatsApp bulanan, kami membangun pengirim pesan WhatsApp otomatis yang dikelola penuh dari dalam aplikasi PINISI 8.
Sistem ini memiliki 11 skenario pesan otomatis (Trigger) yang dikirimkan ke 2 sasaran grup:
- Pertama, ke Grup Internal Penyelenggara (9 trigger): mulai dari pengingat H-15 sampai H-1, peringatan jika kesiapan kelas berstatus kuning/merah, pembaruan checklist dan bukti dukung, hingga instruksi eskalasi dari Kepala Balai dan Kasi Penyelenggaraan.
- Kedua, ke Grup Kelas Peserta (2 trigger): untuk menyiarkan pengumuman pembukaan pelatihan dan pengingat pengisian evaluasi KLOP.
Agar tetap sopan dan tidak mengganggu waktu istirahat, bot ini dilengkapi fitur "Jam Hening" sehingga tidak mengirim pesan otomatis di malam hari.

[Detail Teknis Singkat]:
Dari sisi teknis, mesin pengirim dibangun mandiri (self-hosted) menggunakan Node.js 22 dan pustaka Baileys di port lokal 3001 yang dikontrol dari Laravel melalui antarmuka 7 tab khusus role Sistem (/sistem/wa-gateway). Bot dikunci satu arah (outbound-only khusus grup @g.us), dilengkapi proteksi deduplikasi harian agar pengingat yang sama tidak terkirim dua kali sehari, jeda anti-spam 10 detik (cooldown debounce), serta bersifat fail-safe sehingga jika koneksi WA terputus, proses simpan data di aplikasi utama tetap berjalan normal.
```

---

## SLIDE 8 — Migrasi Drive PU & Backup Email M365
```text
Selanjutnya pada Slide ke-8, saya menyusun dua panduan teknis resmi sekaligus mendampingi pegawai secara langsung terkait peralihan layanan Microsoft 365 ke penyimpanan internal Kementerian PU.

[1. Pemindahan File OneDrive ke Drive PU]:
Terkait pemindahan berkas kerja dari OneDrive ke Drive PU (drive.pu.go.id) yang memiliki kuota 10 GB per pegawai, kami menyiapkan 2 cara sesuai ukuran data pegawai:
- Cara A (Lewat Browser): Untuk pegawai dengan berkas di bawah 5 GB, cukup login SSO di kolaborasi.pu.go.id lalu unggah folder langsung lewat browser tanpa instal aplikasi.
- Cara B (Lewat Aplikasi Nextcloud Desktop): Untuk data besar dan banyak folder, kami menggunakan aplikasi Nextcloud Desktop dengan fitur "Virtual Files" dan "Free up space". Dengan fitur ini, pegawai bisa menyalin seluruh folder kerja OneDrive ke Drive PU hingga bertanda centang hijau (tersimpan aman di server PU), lalu mengosongkan kembali ruang hard disk laptop tanpa menghapus file di cloud.

[2. Backup Email Microsoft 365 via Mozilla Thunderbird]:
Untuk mengamankan arsip surat elektronik kedinasan (@pu.go.id) sebelum masa lisensi M365 berakhir, kami mendampingi pencadangan email ke laptop menggunakan aplikasi gratis Mozilla Thunderbird:
- Secara teknis, karena deteksi otomatis mengarah ke server lama, kami menyetel konfigurasi manual ke server Office 365 (IMAP port 993 SSL/TLS dan SMTP port 587 STARTTLS dengan autentikasi OAuth2) serta mengaktifkan fitur Subscribe agar seluruh folder tampil lengkap.
- Secara operasional, seluruh isi Kotak Masuk, Pesan Terkirim, dan Arsip disalin (menggunakan menu "Salin Ke", bukan "Pindahkan") ke "Folder Lokal / backup mail" di laptop hingga jumlah pesannya cocok, lalu folder arsip lokalnya disalin lagi ke flashdisk sebagai cadangan kedua yang tetap bisa dibuka kapan saja meskipun tanpa internet.
```

---

## SLIDE 9 — Penyusunan SK Pelatihan Kedinasan
```text
Selanjutnya pada Slide ke-9, saya membantu administrasi SK Kepala Balai untuk dua pelatihan kedinasan tahun 2026:
1. SK No. 98: Pelatihan PBJP Level 1 (Daring) — 70 JP, 40 peserta ASN, kerja sama Pusdiklat LKPP.
2. SK No. 102: Pelatihan Pemeriksaan Kerusakan Bangunan Gedung (Klasikal) — 67 JP, 31 peserta dinas teknis daerah, termasuk 8 JP praktik lapangan.

Tugas mencakup penyusunan konsiderans hukum, pembagian kurikulum & jadwal JP, penetapan tim penyelenggara & pengajar, alokasi honorarium SBM, serta validasi data 71 peserta.
```

---

## SLIDE 10 — Persiapan Lab & Pengawasan Ujian PBJP
```text
Pada Slide ke-10, saya mendukung operasional teknis ujian di ruang Lab Komputer:
1. Persiapan Aplikasi & Perangkat: Menginstalasi dan mengonfigurasi aplikasi Exam Browser pada seluruh PC All-in-One peserta, serta memastikan perangkat keras (display, mouse, webcam) dan jaringan berjalan lancar sebelum ujian dimulai.
2. Monitoring & Pengawasan Ujian: Bertugas bersama Tim IT balai untuk memonitor sistem sekaligus mengawasi langsung jalannya ujian sertifikasi PBJP agar kondusif dan bebas kendala teknis.
```

---

## SLIDE 11 — Troubleshooting CCTV & Infrastruktur Balai
```text
Pada Slide ke-11, saya membantu pemeliharaan infrastruktur keamanan balai:
1. Bersama Tim GEMPI dan Cak Imin, kami melakukan troubleshooting sistem CCTV pada ruang kontrol utama.
2. Kegiatan meliputi pengecekan tampilan multi-channel kamera di layar monitor, penelusuran koneksi jaringan switch/router serta perangkat perekam NVR/DVR, hingga memastikan seluruh titik kamera kembali tampil normal.
```

---

## SLIDE 12 — Sosialisasi Transisi Migrasi M365 Pusdatin
```text
Terakhir pada Slide ke-12, saya mengikuti kegiatan sosialisasi dan koordinasi teknis bersama Pak Teddy dan Ibnul:
1. Mengikuti rapat koordinasi daring melalui Microsoft Teams yang diselenggarakan oleh Pusdatin Kementerian PU (berdasarkan Surat Undangan No. UM0102/B/Sd/2026/384).
2. Membahas tindak lanjut kebijakan migrasi ekosistem kerja Kementerian PU dari Microsoft 365 ke aplikasi alternatif berbasis open source pada TA 2027, mencakup tata cara peralihan 23.961 akun ke Portal Kolaborasi SSO EHRM, batas kuota penyimpanan 10 GB per akun hingga 31 Desember 2026, penataan arsip kedinasan, serta jadwal konsultasi helpdesk BPSDM.

Sekian pemaparan Laporan Bulanan Magang Periode ke-3 ini. Terima kasih atas perhatian Bapak, Ibu, dan rekan-rekan sekalian. Waktu saya kembalikan untuk sesi diskusi.
```
