# Laporan Bulanan Magang – Periode 3

## Evaluasi Kinerja & Pengembangan Sistem Informasi Kedinasan
- **Pelaksana Teknis:** Syahril Akbar (NIM / Identitas Pengembang Web)
- **Unit Penempatan:** Balai Pengembangan Kompetensi Pekerjaan Umum Wilayah VIII Makassar
- **Rentang Periode:** 12 Oktober 2026 – 06 November 2026 (Periode 3)
- **Fokus Pelaporan:** Rekayasa Perangkat Lunak, Integrasi Layanan Terpusat, Otomasi Notifikasi, dan Tata Kelola Keandalan Infrastruktur

## Rumpun deliverables Utama (Fokus Pengembang)
- **Identitas & Akses Terpusat:** OAuth2 Identity Provider (SSO), manajemen klien, direktori data pegawai M2M, dan sinkronisasi lintas satelit.
- **Operasional Pos Jaga & Tamu:** Buku tamu mandiri, konsol pos keamanan (/pos), validasi biner foto anti-RCE, dan PWA standalone.
- **Analitik & Layanan Interaksi:** Tracker pengunjung real-time (anonymized IP hash), eksportir Excel streaming, dan engine helpdesk ber-tiket resmi.
- **Otomasi Gateway Mandiri:** WhatsApp bot daemon (Baileys) self-hosted, pengawas proses lintas OS, quiet hours, dan deduplikasi pesan.
- **Penugasan Khusus & Tata Kelola Balai:** Migrasi data OneDrive ke Drive PU (Nextcloud virtual files), pencadangan email Thunderbird, operator teknis diklat, dan penguatan pertahanan server lokal.

## Dokumentasi Sistem Terverifikasi
![Dashboard Utama SiDAENG v2.0 Modern Gov](screenshots/02-dashboard-admin.png)
*Gambar 1.1: Dashboard Pengendali Utama SiDAENG BPSDM Kementerian PU Wilayah VIII Makassar (Live Production sidaengpumakassar.com).*

---

**Catatan presenter:**
"Selamat pagi Bapak, Ibu, dan rekan-rekan pengembang sekalian yang saya hormati.

Pada kesempatan kali ini, perkenankan saya memaparkan Laporan Bulanan Magang Periode ke-3, terhitung sejak 12 Oktober hingga 6 November 2026 di Balai Pengembangan Kompetensi Pekerjaan Umum Wilayah VIII Makassar.

Berbeda dengan periode sebelumnya yang berfokus pada fondasi antarmuka CMS dan penataan modul dasar, pada bulan ketiga ini fokus rekayasa sistem diarahkan secara mendalam pada arsitektur integrasi lintas aplikasi, penguatan keamanan data kedinasan, otomasi layanan interaktif, serta digitalisasi operasional lapangan.

Secara garis besar, terdapat lima pilar sistem yang telah diselesaikan:
Pertama, implementasi Identity Provider terpusat berbasis OAuth2 Single Sign-On menggunakan Laravel Passport untuk mengonsolidasikan akun aparatur ke seluruh aplikasi satelit.
Kedua, digitalisasi Pos Keamanan dan Buku Tamu mandiri yang dilengkapi teknologi Progressive Web App serta validasi keamanan berkas tingkat biner.
Ketiga, sistem analitik statistik pengunjung berbasis privacy-preserving IP hash beserta modul Helpdesk pengaduan masyarakat bertiket resmi.
Keempat, rekayasa WhatsApp Gateway mandiri 100% self-hosted menggunakan Baileys engine untuk mendistribusikan notifikasi diklat PINISI 8 secara otomatis dan efisien.
Dan kelima, kontribusi strategis pada migrasi penyimpanan cloud Drive PU, pencadangan email aparatur, serta pemeliharaan keandalan server lokal.

Mari kita masuk ke pembahasan teknis mendalam dari pilar pertama, yaitu arsitektur Single Sign-On dan integrasi direktori pegawai."
