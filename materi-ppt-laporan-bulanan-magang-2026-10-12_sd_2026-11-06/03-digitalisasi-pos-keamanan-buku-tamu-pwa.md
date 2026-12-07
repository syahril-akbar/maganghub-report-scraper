# Digitalisasi Pos Keamanan, Buku Tamu Mandiri, & Akses Cepat PWA

## Arsitektur Konsol Pos Jaga & Siklus Kunjungan Tamu
- **Konsol Operasional Petugas Keamanan (`/pos`):**
  - Antarmuka khusus pos satpam dengan palet resmi Kementerian PU (`#0B3D91`), dirancang ringkas dengan pemisahan 4 tab status kerja:
    - **Tamu Aktif (`active`):** Menampilkan daftar pengunjung yang saat ini berada di dalam lingkungan kantor balai.
    - **Menunggu Verifikasi (`waiting`):** Antrean registrasi tamu mandiri yang belum divalidasi identitas fisiknya di pos.
    - **Riwayat Kunjungan (`history`):** Arsip rekaman tamu yang telah selesai dan keluar (*check-out*).
    - **Semua Data (`all`):** Tinjauan komprehensif seluruh rekam jejak kunjungan.
  - Alur Check-in & Check-out Terstruktur:
    - Verifikasi check-in menetapkan alokasi fisik **Nomor Kartu Visitor** (`nomor_kartu_visitor`) dan merekam `check_in_at`.
    - Mekanisme check-out satu klik merekam `check_out_at` serta menghitung durasi waktu kunjungan secara presisi.
- **Formulir Pendaftaran Mandiri & Poster QR (`/buku-tamu`):**
  - Layanan *self-registration* responsif bagi tamu balai via ponsel cerdas atau kios tablet lobi.
  - Dilengkapi fitur cetak poster resmi ber-QR Code dinamis (`/admin/guest-books/print-poster`) untuk pemindaian instan di pintu masuk balai.

## Penguatan Keamanan Berkas & Kapabilitas Progressive Web App (PWA)
- **Validasi Ketat Berkas Foto Tamu (Mitigasi RCE / Arbitrary File Upload):**
  - Implementasi validasi ganda pada controller: selain pembatasan MIME type di form request, payload biner foto diverifikasi menggunakan fungsi native `getimagesizefromstring()` guna memastikan berkas benar-benar gambar valid (bukan skrip PHP/shell berbahaya yang disamarkan).
  - Penyimpanan berkas menggunakan penamaan acak terenkripsi pada storage disk lokal terisolasi tanpa eksekusi langsung.
- **Implementasi Progressive Web App (`/manifest.json` & `sw.js`):**
  - Endpoint dinamis `PwaController@manifest` yang membaca konfigurasi singleton `Setting` (`pwa_name`, `theme_color`, `pwa_icons`).
  - Mendukung mode layar mandiri (*display: standalone*) dengan ikon adaptif (maskable 192px dan 512px) berlogo resmi kantor.
  - Memungkinkan aplikasi pos dipasang langsung (*Add to Home Screen*) di desktop PC pos jaga maupun ponsel petugas tanpa dependensi Google Play Store, lengkap dengan halaman fallback saat jaringan offline (`/offline`).

## Dokumentasi Antarmuka & Verifikasi Lapangan
![Konsol Pos Keamanan Tab Tamu Aktif](screenshots/04-pos-keamanan-console.png)
*Gambar 3.1: Konsol Pos Keamanan (/pos) dengan pembagian tab Tamu Aktif, Menunggu, Riwayat, dan Semua Data dengan aksi Check-in/Check-out instan.*

![Riwayat Tamu & Filter Waktu di Pos Satpam](screenshots/05-pos-keamanan-riwayat-tamu.png)
*Gambar 3.2: Tinjauan Tab Semua Data riwayat kunjungan tamu lengkap dengan pencarian nomor kartu visitor, instansi, dan durasi kunjungan.*

![Portal Registrasi Mandiri Buku Tamu Publik](screenshots/06-buku-tamu-mandiri.png)
*Gambar 3.3: Formulir Registrasi Mandiri Buku Tamu (/buku-tamu) responsif dengan fitur upload foto identitas biner anti-RCE.*

![Poster Resmi Cetak QR Code Buku Tamu](screenshots/08-poster-qr-buku-tamu.png)
*Gambar 3.4: Generator Poster Resmi QR Code Buku Tamu Mandiri (/admin/guest-books/print-poster) siap cetak untuk pintu masuk kantor.*

![Konfigurasi PWA dan Identitas Sistem](screenshots/13-admin-settings.png)
*Gambar 3.5: Panel Konfigurasi Sistem (/admin/settings) penyedia parameter dinamis manifest PWA, tema warna PU, dan aset visual aplikasi.*

---

**Catatan presenter:**
"Bapak, Ibu, dan rekan-rekan sekalian, modul kedua yang saya tuntaskan pada periode ini adalah digitalisasi sistem Pos Keamanan dan Buku Tamu Kedinasan, yang diperkuat dengan teknologi Progressive Web App.

Sebelumnya, buku tamu di lingkungan balai memang sudah berbasis web, namun pengisian dan rekap datanya masih mengandalkan Google Form yang disimpan ke dalam Spreadsheet. Hal ini membuat rekapitulasi terpisah dari sistem utama dan menyulitkan pengawasan real-time terhadap pengunjung yang masih berada di dalam gedung balai pada jam operasional.

Untuk memodernisasi alur tersebut, saya merancang konsol penerima tamu terpusat di rute /pos (digunakan oleh petugas keamanan di Pos Security maupun petugas layanan di meja Lobby ruangan PPID) serta portal pendaftaran mandiri di /buku-tamu untuk masyarakat atau tamu dinas. Begitu tamu selesai mengisi formulir buku tamu, sistem otomatis menerbitkan Kartu Visitor Online (Digital E-Pass) lengkap dengan Nomor Tiket unik (`TM-YYYYMMDD-XXXX`) dan QR Code di ponsel tamu. Tamu cukup menunjukkan Kartu Visitor Online tersebut kepada petugas di Pos Security atau Lobby PPID, lalu petugas memindai (scan) QR kartu visitornya menggunakan fitur Scan QR Tamu atau scanner barcode USB, dan sistem secara otomatis mencatat tamu tersebut telah Check-In beserta waktu kedatangannya. Saat kunjungan selesai, pemindaian ulang otomatis mencatat waktu Check-Out serta menghitung durasi kunjungan.

Dari perspektif keamanan siber, formulir buku tamu mandiri menerima unggahan foto identitas atau selfie tamu. Untuk mencegah celah eksekusi kode berbahaya atau Remote Code Execution, controller menerapkan validasi biner ganda menggunakan getimagesizefromstring() sehingga berkas non-gambar atau skrip berbahaya yang menyamar akan ditolak secara mutlak sebelum menyentuh media penyimpanan.

Selain itu, sistem ini telah dilengkapi spesifikasi Progressive Web App. Melalui PwaController, kami menyediakan manifest dinamis yang dapat dikonfigurasi melalui database. Hasilnya, petugas pos satpam dapat memasang portal pos keamanan langsung ke layar desktop komputer pos atau layar ponsel mereka selayaknya aplikasi native. Aplikasi ini tampil fullscreen tanpa bilah alamat browser dan dilengkapi mekanisme offline fallback saat koneksi jaringan terputus.

Selanjutnya, kita akan melihat bagaimana data lalu lintas sistem ini dipantau melalui Modul Statistik Pengunjung dan bagaimana aduan publik dikelola melalui Helpdesk terpadu."
