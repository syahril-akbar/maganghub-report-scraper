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
