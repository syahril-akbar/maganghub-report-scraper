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
