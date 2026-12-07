# Sistem Absensi Digital QR Code & GPS

## Fitur Presensi & Pencegahan Titip Absen
- **Presensi Akurat QR Code & GPS:** Peserta memindai QR Code di kantor dengan validasi koordinat posisi (GPS) peta digital dan toleransi radius area kerja Balai.
- **Scan Ganda Otomatis & Status Shift:**
  - Pemindaian pertama otomatis mencatat jam masuk (*Hadir* atau *Terlambat* sesuai shift).
  - Pemindaian kedua otomatis mencatat jam pulang (*checkout*).
  - Pulang sebelum jam shift berakhir otomatis ditandai berstatus **Tidak Tuntas**.
- **Pembatasan Perangkat (Device Restriction):** Setiap akun dikunci ke satu perangkat ponsel melalui token identitas unik; upaya masuk dari ponsel lain otomatis ditolak guna mencegah titip absen.

## Pengelolaan Izin & Administrasi Terpadu
- **Alur Persetujuan Izin Mandiri:** Pengajuan izin/sakit mandiri via aplikasi dengan lampiran surat, berstatus *Menunggu* hingga diverifikasi dan disetujui oleh admin pembimbing.
- **Dashboard Pemantauan & Rekapitulasi:**
  - Pemantauan data kehadiran real-time dalam rentang harian, mingguan, dan bulanan (mendukung mode terang & gelap).
  - Manajemen QR Code dinamis dan kalender hari libur kedinasan.
  - Integrasi Ekspor & Impor spreadsheet (XLSX) dengan fitur *Pratinjau Data (Preview)* sebelum disimpan.

> **Slot foto dokumentasi:** Tangkapan layar antarmuka scan QR/GPS di ponsel, riwayat absensi berstatus Hadir/Tidak Tuntas, dan dashboard rekapitulasi admin.

---

**Catatan presenter:**
"Bapak dan Ibu sekalian, pada slide kelima ini saya memaparkan sistem absensi digital yang telah saya bangun dan sesuaikan langsung dengan kebutuhan operasional di Bapekom PU Wilayah VIII Makassar. Sistem ini menggabungkan teknologi pemindaian QR Code dengan validasi posisi GPS secara presisi.

Bagaimana cara kerja sistem ini di lapangan?
Pertama, saat peserta magang tiba di kantor, mereka membuka aplikasi melalui ponsel masing-masing untuk memindai QR Code kehadiran. Sistem secara langsung mencocokkan posisi koordinat GPS peserta menggunakan peta digital. Jika peserta berada di luar radius kantor Balai, presensi otomatis ditolak.

Kedua, sistem ini menggunakan mekanisme scan ganda otomatis yang sangat praktis. Pemindaian pertama di pagi hari otomatis tercatat sebagai jam masuk dengan status Hadir atau Terlambat berdasarkan jadwal shift kerja. Ketika jam kerja selesai, peserta cukup memindai QR Code sekali lagi, dan sistem langsung mencatatnya sebagai jam pulang tanpa perlu memilih tombol manual. Yang menarik, jika peserta melakukan scan pulang sebelum jam kerja shift-nya berakhir, sistem secara cerdas akan memberikan status 'Tidak Tuntas', bukan 'Hadir', sehingga kedisiplinan jam kerja tetap terjaga.

Ketiga, untuk menjawab kekhawatiran klasik seperti kecurangan titip absen, aplikasi ini dilengkapi fitur *Device Restriction*. Sistem secara otomatis mengenali dan mengunci token identitas unik dari perangkat ponsel peserta saat pertama kali masuk. Jika peserta mencoba meminjamkan akunnya untuk diabsenkan lewat ponsel rekan lain, sistem akan langsung menolaknya. Admin juga memiliki kendali penuh untuk mereset perangkat jika peserta memang resmi mengganti ponsel.

Terakhir, di sisi manajemen dan pelaporan, sistem menyediakan dashboard terpadu bagi pembimbing dengan opsi tampilan mode terang maupun gelap. Pembimbing dapat memantau kehadiran harian, mingguan, dan bulanan, mengelola pengajuan izin berlampiran surat dokter, hingga melakukan ekspor dan impor data peserta serta kehadiran ke format file Excel lengkap dengan fitur pratinjau data sebelum disimpan. Hasilnya, seluruh proses administrasi kehadiran magang menjadi serba otomatis, akurat, dan dapat dipertanggungjawabkan secara transparan."
