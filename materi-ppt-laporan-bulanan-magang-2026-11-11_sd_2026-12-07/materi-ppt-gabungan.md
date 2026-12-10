# Laporan Bulanan Magang – Periode 4

## Evaluasi Kinerja DevOps, Migrasi Infrastruktur & Integrasi Sistem
- **Pelaksana Teknis:** Syahril Akbar (Pengembang Web & DevOps)
- **Unit Penempatan:** Balai Pengembangan Kompetensi Pekerjaan Umum Wilayah VIII Makassar
- **Rentang Periode:** 11 November 2026 – 07 Desember 2026 (Periode 4)
- **Fokus Pelaporan:** Migrasi Infrastruktur Server (VPS → Server Balai), Orkestrasi Deployment Multi-Aplikasi Tim, Integrasi Lintas Sistem, & Dukungan Operasional Balai

## Ringkasan Pencapaian Utama (KPI Periode 4)
| Pilar Kerja | Capaian Terukur | Status |
|---|---|---|
| **Migrasi Infrastruktur PINISI** | `35/35` tabel (`100%` cocok), `334/334` berkas storage, `274 passed` test suite | Live & Terverifikasi |
| **Deployment Aplikasi Tim (DevOps)** | `3` aplikasi baru live (`kinpro`, `logbook`, `network` di `*.sidaengpumakassar.com`) | Live HTTPS (`200 OK`) |
| **Integrasi & Hardening Sistem** | Penyatuan SSO & data `absensi ↔ logbook`, sinkronisasi `PINISI ↔ SiDAENG`, & audit keamanan | Terintegrasi & Aman |
| **Dukungan Balai & Publikasi** | Operator/Asrot **PU Mengajar 2026**, migrasi Drive PU Kasi, & `12/12` konten `@paguyuban_bapekom8` | Tuntas 100% |

## Dokumentasi Sistem Terverifikasi
![Rapat Evaluasi Proyek TI di Server Balai](screenshots/01-evaluasi-tim-it-balai.jpg)
*Gambar 1.1: Pemaparan progres pengembangan dan evaluasi sistem produksi bersama tim IT Bapekom PU Wilayah VIII Makassar.*

---

**Catatan presenter:**
"Selamat pagi Bapak, Ibu, dan rekan-rekan tim pengembang sekalian yang saya hormati.

Pada kesempatan ini, perkenankan saya memaparkan Laporan Bulanan Magang Periode ke-4, terhitung sejak 11 November hingga 7 Desember 2026 di Balai Pengembangan Kompetensi Pekerjaan Umum Wilayah VIII Makassar.

Berbeda dengan periode sebelumnya yang berfokus pada pengembangan fitur dan modul aplikasi, pada bulan keempat ini peran saya bergeser secara signifikan ke arah **rekayasa DevOps dan tata kelola infrastruktur produksi**. Fokus utama saya adalah memindahkan kendali aplikasi ke server kantor balai, men-deploy proyek-proyek yang dibangun oleh tim ke lingkungan produksi, serta memastikan seluruh sistem saling terintegrasi dengan aman.

Secara garis besar, ada empat pilar pencapaian pada periode ini:
Pertama, **migrasi penuh sistem PINISI** dari VPS cloud eksternal ke Server Kantor berbasis Laravel Herd dengan kecocokan data 100 persen dan strategi rollback di bawah 5 menit.
Kedua, **deployment tiga aplikasi tim** ke domain resmi balai—yaitu Kinpro, Logbook Magang, dan Sistem Monitoring Jaringan.
Ketiga, **integrasi lintas sistem dan penguatan keamanan**, mencakup penyatuan ekosistem Absensi dengan Logbook Magang serta sinkronisasi data pelatihan PINISI ke SiDAENG.
Dan keempat, **dukungan operasional balai dan komunikasi publik**, mulai dari menjadi operator dan asrot PU Mengajar 2026, pendampingan migrasi Drive PU, hingga penuntasan 12 konten publikasi media sosial.

Mari kita masuk ke pembahasan utama pertama: arsitektur dan alur cutover migrasi server PINISI ke Server Balai."


---

# Migrasi PINISI: Arsitektur & Alur Cutover (VPS → Server Balai)

## Spesifikasi Sumber vs Target Migrasi (21 November 2026)
- **Domain Publik:** `https://pinisi.sidaengpumakassar.com` (di balik **Cloudflare Flexible SSL**)
- **Sumber (VPS Lama):** DomaiNesia aaPanel (`103.191.63.182` / `sarnaenib84`), path `/www/wwwroot/pinisi8-bapekom8`, **MySQL `8.0.45`**
- **Target (Server Kantor):** Windows Server — **Laravel Herd** (`192.168.30.200` / Publik `27.123.222.217`), path `C:\Users\PC-30\Herd\pinisi8-bapekom8`, **PHP `8.4.27`**, **MariaDB `12.3.2`**, **Node `v24.19.0`**

```mermaid
flowchart LR
    A["VPS DomaiNesia aaPanel\n103.191.63.182 | MySQL 8.0.45"] -->|"1. php artisan down\n2. Dump & Normalisasi Collation"| B["Transfer Database & 334 Berkas Storage"]
    B -->|"3. Import MariaDB 12.3.2\n4. Junction & Nginx Herd"| C["Server Kantor (Laravel Herd)\n192.168.30.200 | PHP 8.4.27"]
    D["Pengguna Publik"] -->|"HTTPS"| E["Cloudflare Flexible SSL\npinisi.sidaengpumakassar.com"]
    E -->|"Cutover A Record -> 27.123.222.217"| C
    A -.->|"Standby Rollback < 5 Menit\n(php artisan up + revert DNS)"| E
```

## Konfigurasi Produksi & Otomasi Server Kantor
| Komponen | Implementasi Teknis di Server Balai |
|---|---|
| **Routing & Junction Herd** | `C:\Users\PC-30\Herd\pinisi.sidaengpumakassar.com` → `C:\Users\PC-30\Herd\pinisi8-bapekom8` |
| **Nginx & HTTPS Proxy** | `pinisi.sidaengpumakassar.com.conf` (`listen 0.0.0.0:80/443 ssl`, `fastcgi_param HTTPS on`, `client_max_body_size 128M`) |
| **Database & Collation** | MariaDB `12.3.2` (`127.0.0.1:3306`, DB `pinisi_qjtp5r`), normalisasi `utf8mb4_0900_ai_ci` → `utf8mb4_unicode_ci` |
| **Storage Link** | Directory junction `public\storage` → `storage\app\public` (`334` berkas utuh) |
| **Task Scheduler** | Windows Task Scheduler `PinisiScheduleRun` berjalan setiap `1` menit (`php artisan schedule:run`) |
| **WhatsApp Gateway** | Node `v24.19.0` (`whatsapp-service/server.js`) di `127.0.0.1:3001` via `Pinisi_WA.vbs` (Startup Windows) |
| **Proteksi Downtime** | `"autoUpdate": false` di `config.json` Herd + `Herd_Startup.vbs` otomatis saat server reboot |

## Mitigasi Risiko & Pengujian Pasca-Cutover
- **Verifikasi Endpoint Publik:** `GET /` → `302` ke `/dashboard`, `GET /login` → `200 OK` (aset `https://` bersih tanpa *mixed-content*), dan berkas PDF delta `/storage/bukti/4581/...pdf` → `200 OK`.
- **WhatsApp Gateway:** `http://127.0.0.1:3001/health` → `{"ok":true}`, `/status` → `200 OK` (`waiting_qr`).
- **Standby Rollback (< 5 Menit):** VPS lama tetap dipertahankan dalam status `php artisan down --retry=60` selama 24–72 jam sebagai jaring pengaman instan.

## Dokumentasi Teknis Migrasi
![Konfigurasi Laravel Herd & Status Layanan PINISI](screenshots/02-migrasi-pinisi-herd-server-balai.jpg)
*Gambar 2.1: Pengecekan langsung konsol Laravel Herd dan performa Server Kantor (PC-30) saat migrasi layanan produksi balai.*

---

**Catatan presenter:**
"Slide ini menjelaskan bagaimana proses migrasi sistem PINISI dari VPS DomaiNesia ke Server Kantor balai dilakukan secara terstruktur tanpa kehilangan data.

Secara arsitektur, kita memindahkan beban aplikasi dari lingkungan Linux aaPanel dengan MySQL 8.0.45 ke Server Kantor Windows menggunakan Laravel Herd dengan PHP 8.4.27 dan MariaDB 12.3.2. Tantangan utamanya adalah perbedaan engine database—sehingga saat dump final diambil setelah VPS masuk mode maintenance, kami melakukan normalisasi collation dari utf8mb4_0900_ai_ci ke utf8mb4_unicode_ci agar seluruh skema dan indeks terbaca mulus di MariaDB.

Selain aplikasi web dan Nginx, seluruh layanan pendukung juga ikut dipindahkan: Task Scheduler untuk cron job per menit, WhatsApp Gateway berbasis Node.js di port 3001 lewat skrip startup otomatis, serta menonaktifkan auto-update Laravel Herd agar tidak memicu restart mendadak di jam kerja.

Untuk menjaga keamanan cutover, VPS lama tidak langsung dimatikan, melainkan disiagakan dalam mode maintenance selama 24 hingga 72 jam. Jika terjadi kendala darurat, rollback dapat dilakukan di bawah 5 menit cukup dengan mengembalikan A record Cloudflare ke IP VPS lama."


---

# Verifikasi & Visualisasi Data Migrasi Database PINISI

## Ringkasan Integritas Migrasi (`MySQL 8.0.45` → `MariaDB 12.3.2`)
| Indikator Verifikasi | Hasil VPS Lama | Hasil Server Balai | Status |
|---|---|---|---|
| **Jumlah Tabel Database** | `35` tabel | `35` tabel | **100% Cocok** |
| **Berkas Storage (`storage/app/public`)** | `334` berkas | `334` berkas | **100% Utuh** |
| **Automated Test Suite (`php artisan test`)** | — | `274 passed, 1 skipped` (`1.469 assertions`) | **Lulus Penuh** |
| **Kesiapan Rollback** | `php artisan down` | Standby `24–72` jam | **< 5 Menit** |

## Visualisasi Distribusi Data Tabel Terbesar yang Dipindahkan
![Grafik Distribusi Baris Database PINISI yang Dimigrasi](charts/migrasi_pinisi_database_chart.png)
*Gambar 3.1: Distribusi jumlah baris pada tabel-tabel utama database `pinisi_qjtp5r` (total 13.719+ baris data aktif terverifikasi cocok 100% antara VPS dan Server Balai).*

## Tabel Lengkap Verifikasi 35 Tabel Database (`pinisi_qjtp5r`)
### A. 22 Tabel Data Inti (Cocok 100%)
| No | Nama Tabel | Baris VPS | Baris Balai | Status | No | Nama Tabel | Baris VPS | Baris Balai | Status |
|---:|---|---:|---:|---|---:|---|---:|---:|---|
| 1 | `notifications` | 8.415 | 8.415 | Cocok | 12 | `pelatihans` | 34 | 34 | Cocok |
| 2 | `monitoring_peserta` | 2.087 | 2.087 | Cocok | 13 | `pengajars` | 32 | 32 | Cocok |
| 3 | `checklists` | 1.281 | 1.281 | Cocok | 14 | `model_has_roles` | 27 | 27 | Cocok |
| 4 | `buktis` | 477 | 477 | Cocok | 15 | `pelatihan_pengajar` | 18 | 18 | Cocok |
| 5 | `wa_logs` | 292 | 292 | Cocok | 16 | `users` | 17 | 17 | Cocok |
| 6 | `log_aktivitas` | 255 | 255 | Cocok | 17 | `pustaka_sops` | 14 | 14 | Cocok |
| 7 | `template_sops` | 181 | 181 | Cocok | 18 | `app_settings` | 12 | 12 | Cocok |
| 8 | `pelatihan_user` | 105 | 105 | Cocok | 19 | `wa_templates` | 11 | 11 | Cocok |
| 9 | `rekap_klops` | 65 | 65 | Cocok | 20 | `roles` | 6 | 6 | Cocok |
| 10 | `migrations` | 46 | 46 | Cocok | 21 | `monitoring_isus` | 1 | 1 | Cocok |
| 11 | `monitoring_recaps` | 34 | 34 | Cocok | 22 | `wa_settings` | 1 | 1 | Cocok |

### B. Tabel Trafik Live & Tabel Sistem (13 Tabel)
| Kategori | Nama Tabel | Baris VPS | Baris Balai | Keterangan |
|---|---|---:|---:|---|
| **Trafik Live Aktif** | `sessions` / `cache` | `67` / `0` | `76` / `1` | Bertambah wajar karena sesi pengguna langsung aktif pasca-cutover |
| **11 Tabel Sistem/Kosong** | `exports`, `failed_import_rows`, `failed_jobs`, `imports`, `job_batches`, `jobs`, `cache_locks`, `model_has_permissions`, `password_reset_tokens`, `permissions`, `role_has_permissions` | `0` | `0` | Cocok (tidak ada antrean gagal atau data tertinggal) |

---

**Catatan presenter:**
"Pada slide ini, kita melihat pembuktian kuantitatif dari proses migrasi database PINISI.

Dari total 35 tabel pada database pinisi_qjtp5r, seluruhnya—100 persen—berhasil dipindahkan dan diverifikasi baris demi baris. Data operasional terbesar yang dipindahkan mencakup 8.415 baris notifikasi sistem, 2.087 baris monitoring peserta, 1.281 baris checklist penyelenggaraan, 477 berkas bukti dukung, 292 log pengiriman WhatsApp, serta 255 log aktivitas.

Untuk tabel sessions dan cache, jumlah baris di server balai sedikit bertambah menjadi 76 dan 1 karena pengguna langsung mengakses sistem secara live setelah cutover DNS selesai. Sementara 11 tabel sistem lainnya tercatat 0 baris, menandakan tidak ada job yang gagal atau antrean yang tersangkut.

Selain database, 334 berkas lampiran di direktori storage—mulai dari avatar, bukti dukung, pustaka SOP, hingga tanda tangan—tertransfer utuh dan dapat diakses normal. Sebagai validasi akhir di server tujuan, seluruh test suite yang berjumlah 274 pengujian dan 1.469 assertion dinyatakan lulus penuh."


---

# DevOps & Orkestrasi Deployment Multi-Aplikasi Tim

## Portofolio Deployment Produksi di Server Balai (`*.sidaengpumakassar.com`)
Selain migrasi PINISI, peran DevOps pada periode ini berfokus men-deploy dan menstabilkan proyek-proyek yang dikembangkan oleh tim ke server produksi lokal di bawah Cloudflare SSL:

| Proyek & Domain | Tanggal Deploy | Stack Teknologi | Cakupan Pekerjaan DevOps |
|---|---|---|---|
| **Kinpro**<br>`kinpro.sidaengpumakassar.com` | 20 Nov 2026 | Web App + MySQL/MariaDB | Instalasi paket, impor database `kemenpu2.sql`, mode produksi, konfigurasi domain & HTTPS proxy, verifikasi halaman login |
| **Logbook Magang**<br>`logbook.sidaengpumakassar.com` | 26 Nov 2026 | Laravel + Inertia React + MariaDB | Instalasi Composer & npm, build Vite produksi, directory junction Herd, SSL lokal, vhost Nginx, `trustProxies`, verifikasi `HTTP 200` |
| **Monitoring Jaringan**<br>`network.sidaengpumakassar.com` | 03 Des 2026 | Web App + Background Worker | Deployment server lokal, konfigurasi SSL & web server, aktivasi background worker & auto-start layanan |

## Rekayasa Troubleshooting & Stabilisasi Deployment
- **Isolasi Aset Produksi Vite (`public/hot`):** Menghapus file `public/hot` pada Logbook Magang yang sempat mengarahkan request aset ke dev server lokal, lalu membangun ulang aset produksi (`npm run build`).
- **Kompatibilitas Reverse Proxy & Cloudflare SSL:** Menyetel konfigurasi `trustProxies` di Laravel serta parameter `fastcgi_param HTTPS on` pada Nginx Herd agar redirect, CSRF, dan URL aset berjalan aman via `https://`.
- **Penyesuaian Lingkungan Windows & MariaDB:** Mengatasi penolakan kredensial root MariaDB di `.env` serta menjalankan skrip build `npm` melalui `cmd` saat kebijakan eksekusi PowerShell membatasi skrip lokal.
- **Evaluasi Lintas Tim IT & DBA (26 Nov):** Melaporkan progres deployment tiap proyek, menampung masukan pengembangan fitur, serta menyelaraskan rencana integrasi basis data bersama divisi DBA.

## Dokumentasi Deployment Produksi
![Deployment Aplikasi Tim di Server Kantor](screenshots/04-devops-server-balai-deployment.jpg)
*Gambar 4.1: Konfigurasi langsung deployment dan layanan latar belakang pada Server Kantor untuk aplikasi tim (`*.sidaengpumakassar.com`).*

![Presentasi Evaluasi Tim IT Balai](screenshots/04-evaluasi-tim-it-balai-2.jpg)
*Gambar 4.2: Pemaparan progres deployment dan evaluasi lintas proyek bersama tim IT dan pembimbing di ruang rapat balai.*

---

**Catatan presenter:**
"Selain migrasi PINISI, porsi pekerjaan terbesar saya di bulan keempat adalah bertindak sebagai DevOps untuk men-deploy proyek-proyek yang dibangun tim ke server produksi balai.

Ada tiga aplikasi baru yang berhasil kita rilis ke domain resmi sidaengpumakassar.com: pertama, aplikasi Kinpro pada 20 November lengkap dengan impor database kemenpu2.sql; kedua, aplikasi Logbook Magang berbasis Laravel dan Inertia React pada 26 November; dan ketiga, Sistem Monitoring Jaringan pada 3 Desember lengkap dengan background worker dan auto-start.

Dalam proses deployment di lingkungan Windows dengan Laravel Herd dan Cloudflare Flexible SSL, ada beberapa kendala teknis yang berhasil kita selesaikan—seperti penghapusan file public/hot agar aset Vite tidak mengarah ke server development lokal, penambahan parameter fastcgi HTTPS dan trustProxies agar tidak terjadi infinite redirect, serta penyesuaian kredensial MariaDB dan eksekusi build npm.

Dengan selesainya seluruh deployment ini, aplikasi-aplikasi tim tidak lagi hanya berjalan di laptop masing-masing pengembang, melainkan sudah siap diuji dan digunakan secara publik."


---

# Integrasi Ekosistem Absensi ↔ Logbook Magang & Hardening Keamanan

## Penyatuan Autentikasi & Single Source of Truth (`27 & 30 Nov, 01 Des 2026`)
- **Single Sign-On Internal (`Absensi → Logbook`):** Pengguna yang telah masuk di `absensi.sidaengpumakassar.com` langsung terhubung ke Logbook Magang tanpa perlu login ulang, termasuk pembukaan formulir logbook dalam satu layar terpadu dan tombol kembali ke beranda Absensi.
- **Sumber Data Tunggal:** Data pegawai, divisi, periode magang, hari libur nasional, dan aturan akhir pekan disinkronkan langsung dari Absensi sebagai sumber utama guna mencegah duplikasi data.
- **Akses Pembimbing & Pembersihan Demo:** Pengaturan hak akses khusus akun pembimbing serta pembersihan data demo sebelum penggunaan produksi.

## Penyempurnaan Alur Kerja & Fitur Pelaporan
- **Efisiensi Pengisian Harian:** Aturan pengisian diperbarui agar logbook dapat langsung dicicil segera setelah absen masuk (tanpa menunggu pukul 15.00 WITA), dengan formulir ringkas (uraian pekerjaan + unggah foto).
- **Pelacakan Status & Navigasi:** Penandaan otomatis status *Terkirim* dan *Tidak Tuntas* untuk draf hari sebelumnya, grafik ringkasan beranda, notifikasi komentar, serta filter tanggal/bulan/tahun yang mempertahankan posisi filter saat navigasi.
- **Lintas Perangkat & Ekspor:** Penautan perangkat via kamera/QR, pratinjau bukti foto di mobile & desktop, serta ekspor Excel bertautan dokumentasi.
- **Pembaruan Menu Pengajuan Izin Admin (`Absensi`):** Filter dan pencarian lengkap, sinkronisasi otomatis status kehadiran & alur penolakan, pratinjau lampiran *lightbox*, dan cetak laporan PDF resmi.

## Security Hardening & Audit Keamanan (27 Nov 2026)
- Melakukan pemeriksaan keamanan menyeluruh pada server produksi, mendeteksi dan membersihkan berkas asing yang berpotensi mengganggu keamanan sistem, memperbarui kata sandi akses sistem secara berkala, serta memverifikasi ulang alur otorisasi admin.

## Dokumentasi Integrasi & Pelaporan
![Laporan Rekapitulasi Logbook Magang Berkop Resmi](screenshots/05-laporan-rekapitulasi-logbook-pdf.jpg)
*Gambar 5.1: Hasil cetak PDF Laporan Rekapitulasi Logbook Magang berkop surat resmi KemenPU yang terintegrasi dengan sistem Absensi.*

---

**Catatan presenter:**
"Setelah aplikasi Logbook Magang berhasil di-deploy, fokus berikutnya pada 27 hingga 30 November adalah menyatukannya secara penuh dengan sistem Absensi Karyawan.

Sebelumnya, peserta dan admin harus mengelola data secara terpisah. Kini, Absensi menjadi sumber data tunggal untuk pegawai, divisi, periode, hingga hari libur nasional. Begitu peserta melakukan absen masuk, mereka bisa langsung mencicil logbook dari layar yang sama tanpa login ulang, dan hasil rekapitulasi akhirnya bisa langsung diekspor ke Excel.

Di sisi pengamanan, pada 27 November kami juga melakukan audit keamanan server, membersihkan berkas asing yang mencurigakan, serta melakukan rotasi kata sandi akses sistem untuk menjaga integritas layanan produksi."


---

# Integrasi Data SiDAENG ↔ PINISI & Optimasi Layanan Publik

## Integrasi Lintas Sistem (`PINISI ↔ SiDAENG`)
- **Sinkronisasi Data Pelatihan Publik (01 Des):** Menghubungkan data pelatihan dari PINISI ke halaman depan SiDAENG dengan penyaringan ketat agar hanya informasi publik yang ditampilkan.
- **Sinkronisasi Jenjang Pendidikan SD/SMP & Ekspor Excel (03 Des):** Pembaruan skema data dan sinkronisasi jenjang pendidikan antara Web PINISI dan SiDAENG hingga fitur ekspor rekapitulasi Excel.

## Pemeliharaan & Optimasi Layanan Publik SiDAENG
- **Buku Tamu Publik & Terminal POS Security (11 Nov):** Memperbaiki validasi berlapis unggahan foto dan dokumen PDF pada antarmuka dinamis, menambah opsi kamera/unggah pada input manual POS, serta menyediakan akses cetak stand QR.
- **Metadata Berbagi Artikel Berita (16 Nov):** Menyelaraskan judul, deskripsi, kata kunci, URL kanonis, dan gambar sampul (*Open Graph*) pada halaman detail berita beserta pengujian otomatis agar pratinjau tautan tampil akurat saat dibagikan.
- **Bapekom TV Smart Display (03 Des):** Merapikan dan mengoptimalkan tata letak antarmuka siaran lobi untuk resolusi layar Smart TV.

## Stabilisasi Pra-Migrasi PINISI (11 Nov)
- **Impor Peserta & Parser XML Rich Text XLSX:** Memperlebar kolom tabel monitoring peserta, menyatukan logika impor, dan memperbaiki parser XML sel teks kaya Excel agar impor massal bebas gagal.
- **Integritas Data Produksi:** Membersihkan data bukti dummy produksi serta menyesuaikan logika reset status otomatis *checklist* penyelenggaraan saat bukti dukung terakhir dihapus (dengan penekanan *event observer* agar tidak memicu notifikasi massal).

## Dokumentasi Layanan Publik SiDAENG & PINISI
![Monitoring per Pelatihan PINISI Pasca-Sinkronisasi](screenshots/06-pinisi-live-monitoring-pendidikan.jpg)
*Gambar 6.1: Tampilan live `pinisi.sidaengpumakassar.com/pimpinan/monitoring` pasca-pembaruan kolom tingkat pendidikan dan sinkronisasi data ke SiDAENG.*

---

**Catatan presenter:**
"Pilar teknis ketiga adalah integrasi data antara PINISI dan SiDAENG serta pemeliharaan layanan publik yang sudah berjalan.

Pada SiDAENG, kami menghubungkan data pelatihan dari PINISI ke halaman depan publik dengan penyaringan data sensitif, menyelaraskan jenjang pendidikan hingga ekspor Excel, memperbaiki metadata berbagi tautan berita, menyempurnakan fitur unggah foto dan PDF pada Terminal POS Security, serta merapikan tampilan Bapekom TV agar proporsional di layar Smart TV lobi.

Sementara pada PINISI sebelum proses migrasi dijalankan, kami juga memperbaiki parser XML rich text XLSX untuk impor peserta, membersihkan data bukti dummy produksi, dan merapikan aturan reset status otomatis checklist agar seluruh data bersih sebelum dipindahkan ke Server Balai."


---

# Dukungan Operasional Balai, PU Mengajar 2026 & Komunikasi Publik

## 1. Kepanitiaan & Operator Teknis PU Mengajar 2026 (`12–19 Nov 2026`)
| Tahap Kegiatan | Tanggal | Peran & Output Nyata |
|---|---|---|
| **Rapat Koordinasi & Geladi Kotor** | 12–13 Nov | Uji kesiapan materi tayangan, perangkat presentasi, dan sinkronisasi ritme transisi pemateri |
| **Produksi Media Games** | 17 Nov | Mendesain 9 jenis infrastruktur/media permainan, mencetak `9` rangkap kartu, laminasi, & finishing |
| **Geladi Bersih On-Site** | 18 Nov | Penyesuaian posisi perangkat, pencahayaan layar, dan audio langsung di lokasi Sekolah Rakyat Sudiang |
| **Hari-H Pelaksanaan** | 19 Nov | Bertugas sebagai **Operator & Asrot** memastikan transisi sesi, audio, dan visual berjalan lancar |

## 2. Pendampingan Migrasi Cloud & Email Pejabat (`25 Nov 2026`)
- Mendampingi **Kepala Seksi Penyelenggaraan** memindahkan arsip data dari **OneDrive ke Drive PU (`drive.pu.go.id`)** berbasis Nextcloud *virtual files* untuk efisiensi ruang penyimpanan laptop.
- Melakukan **backup arsip email kantor ke Mozilla Thunderbird** agar data korespondensi kedinasan tersimpan aman secara lokal.

## 3. Publikasi Media Sosial & Desain Grafis Balai (`01–07 Des 2026`)
- **Instagram `@paguyuban_bapekom8`:** Menyelesaikan pengeditan carousel, penulisan caption laporan, dan publikasi `6` konten terakhir (HUT RI ke-81, Vaksinasi HPV, Public Speaking, Senam Lingkungan, Tanam Pohon Harbak PU ke-81, Gateball) — menuntaskan total **`12/12` konten periode Juni–November 2026**.
- **Konten DWP & Desain Canva:** Merancang carousel dan mempublikasikan konten DWP Bapekom VIII Makassar (03 Des), mendesain `7` label penanda barisan upacara Satker PU Sulsel di Canva (07 Des), mengikuti lomba voli HUT PU ke-81 (02 Des), serta rapat persiapan Talkshow Episode 87 (07 Des).

## Dokumentasi Kegiatan Lapangan & Publikasi
![Bertugas sebagai Operator PU Mengajar 2026](screenshots/07-operator-pu-mengajar-2026.jpg)
*Gambar 7.1: Bertugas sebagai Operator dan Asrot saat hari-H pelaksanaan kegiatan PU Mengajar 2026 di Sekolah Rakyat Sudiang.*

![Persiapan Lokasi PU Mengajar 2026 di Sekolah Rakyat](screenshots/07-pu-mengajar-sekolah-rakyat.jpg)
*Gambar 7.2: Persiapan teknis dan pemasangan atribut kegiatan PU Mengajar 2026 di Sekolah Rakyat Sudiang.*

![Desain Carousel Publikasi @paguyuban_bapekom8](screenshots/07-publikasi-ig-paguyuban-bapekom8.jpg)
*Gambar 7.3: Penyusunan materi carousel Instagram `@paguyuban_bapekom8` hingga tuntas 12 konten periode Juni–November 2026.*

---

**Catatan presenter:**
"Di luar tugas rekayasa perangkat lunak dan DevOps, saya juga turut berkontribusi langsung dalam agenda operasional balai dan komunikasi publik.

Pada pertengahan November, saya bergabung sebagai panitia, operator, sekaligus asrot pada program PU Mengajar 2026 di Sekolah Rakyat Sudiang—mulai dari rapat persiapan, geladi kotor, memproduksi 9 rangkap kartu permainan edukatif, geladi bersih di lokasi, hingga mengawal kelancaran teknis pada hari-H.

Selain itu, bertepatan dengan hari migrasi PINISI pada 25 November, saya mendampingi Ibu Kasi Penyelenggaraan dalam memindahkan data OneDrive ke Drive PU serta mem-backup arsip email ke Mozilla Thunderbird. Dan pada awal Desember, seluruh target 12 konten Instagram @paguyuban_bapekom8 periode Juni hingga November 2026 berhasil diterbitkan tuntas, disusul desain label upacara 7 balai/satker di Canva dan persiapan Talkshow Episode 87."


---

# Dampak Operasional, Pembelajaran & Rencana Tindak Lanjut

## Dampak Strategis bagi Balai (Periode 4)
1. **Kemandirian Infrastruktur Server Balai:** Pemindahan PINISI dari VPS eksternal serta deployment Kinpro, Logbook Magang, dan Monitoring Jaringan ke Server Kantor (`*.sidaengpumakassar.com`) mengonsolidasikan kendali aset digital dan mengurangi ketergantungan pada server terpisah.
2. **Standar Zero-Risk Cutover:** Penerapan normalisasi collation MySQL→MariaDB, verifikasi baris `35/35` tabel dan `334/334` berkas, eksekusi `274` automated test, serta standby rollback `< 5` menit membentuk SOP migrasi yang dapat direplikasi untuk aplikasi balai lainnya.
3. **Alur Kerja Terintegrasi & Aman:** Penyatuan `Absensi ↔ Logbook` dan `PINISI ↔ SiDAENG` menghilangkan input ganda, sementara audit keamanan rutin menjaga performa serta integritas server.

## Pembelajaran Utama (DevOps & Sistem Terdistribusi)
- Memahami seluk-beluk operasional server produksi berbasis Windows (**Laravel Herd + Nginx + MariaDB + Node.js**) di balik **Cloudflare Flexible SSL**, termasuk manajemen `trustProxies`, parameter `fastcgi HTTPS`, directory junction, dan Task Scheduler.
- Mengasah ketelitian dalam mitigasi risiko cutover database lintas versi (`MySQL 8.0.45` → `MariaDB 12.3.2`) serta pentingnya verifikasi kuantitatif pasca-migrasi.

## Rencana Tindak Lanjut
- **Pemantauan Berkelanjutan:** Memantau stabilitas `pinisi`, `kinpro`, `logbook`, `network`, `absensi`, dan `sidaeng` melalui Sistem Monitoring Jaringan (`network.sidaengpumakassar.com`).
- **Pemeliharaan & Backup Berkala:** Menjaga jadwal backup database otomatis (`mysqldump`), rotasi log layanan, dan pengawasan layanan latar belakang (`Pinisi_WA.vbs`, `PinisiScheduleRun`).
- **Finalisasi Dokumentasi & Serah Terima:** Melengkapi dokumentasi teknis deployment untuk mempermudah pemeliharaan oleh tim IT Balai di periode berikutnya.

---

**Catatan presenter:**
"Sebagai penutup, periode keempat ini menjadi fase konsolidasi infrastruktur yang sangat penting bagi ekosistem digital Bapekom PU Wilayah VIII Makassar.

Seluruh sistem utama kini berjalan terpusat di Server Balai dengan arsitektur yang terverifikasi, pengujian otomatis yang lulus penuh, dan mekanisme pemantauan jaringan yang aktif. Dampak paling nyata adalah efisiensi pengelolaan server, integrasi data lintas aplikasi tanpa input berulang, serta kesiapan operasional harian yang lebih andal.

Ke depan, fokus tindak lanjut kita adalah menjaga stabilitas layanan melalui monitoring jaringan, memastikan backup database dan layanan latar belakang berjalan konsisten, serta melengkapi dokumentasi teknis untuk tim IT Balai.

Demikian paparan Laporan Bulanan Magang Periode 4. Terima kasih atas perhatian Bapak, Ibu, dan rekan-rekan sekalian."

