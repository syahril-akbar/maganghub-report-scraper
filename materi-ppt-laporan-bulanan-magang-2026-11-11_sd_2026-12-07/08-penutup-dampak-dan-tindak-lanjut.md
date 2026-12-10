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
