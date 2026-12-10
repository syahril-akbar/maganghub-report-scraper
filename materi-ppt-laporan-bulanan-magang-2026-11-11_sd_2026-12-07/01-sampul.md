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
