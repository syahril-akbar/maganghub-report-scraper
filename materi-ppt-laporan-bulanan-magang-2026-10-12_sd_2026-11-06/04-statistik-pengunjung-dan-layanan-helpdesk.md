# Pemantau Statistik Pengunjung & Layanan Helpdesk Aduan Publik

## Arsitektur Tracker Pengunjung & Mesin Analitik Data
- **Pencatatan Lalu Lintas Web Presisi (`VisitorTrackerService`):**
  - Mengisolasi pencatatan kunjungan melalui pipeline middleware yang menangkap rute URL (`page_url`), kategori perangkat (*desktop*, *mobile*, *tablet*), browser, dan sistem operasi.
  - *Privacy-Preserving IP Anonymization:* Alamat IP pengguna dienkripsi searah menggunakan *salted SHA-256 hash* (`ip_hash`) sebelum disimpan ke tabel `site_visitors`, menjamin kepatuhan privasi data sekaligus memungkinkan kalkulasi metrik pengunjung unik harian secara akurat.
- **Visualisasi Antarmuka & Ekspor Laporan Excel:**
  - **Pita Metrik Publik (Sleek Ribbon Footer):** Menampilkan metrik transparan di bagian bawah portal publik (Total Kunjungan, Hari Ini, Bulan Ini, dan Pengguna Daring Aktif) dengan tata letak grid adaptif 2x2 pada layar ponsel.
  - **Panel Analisis Administrator (`/admin/visitors`):** Dilengkapi penyaringan preset tanggal (*today, yesterday, this_week, this_month, custom date range*), filter tipe perangkat, serta pencarian multi-kolom.
  - **Pengekspor Excel Mandiri (`SiteVisitorExcelExporter`):** Menghasilkan berkas spreadsheet `.xlsx` resmi secara *streaming OpenXML* tanpa ketergantungan library berat pihak ketiga, hemat memori RAM server, dan siap diaudit.
  - **Proteksi Akses (RBAC):** Rute dan navigasi sidebar dikunci ketat menggunakan middleware `EnsureUserIsAdmin` dan direktif `@hasanyrole('super_admin|admin')`, mencegah kebocoran data analitik ke peran pengguna terbatas (author/editor/security).

## Layanan Pengaduan Mandiri Helpdesk Ber-Tiket Unik (Berbasis Web)
- **Sistem Penerbitan Tiket Resmi (`HD-YYMMDD-XXX`):**
  - Integrasi formulir aduan publik berbasis web yang memproses tiket via `HelpdeskController@store` dengan generator nomor tiket unik berbasis penanggalan harian dan nomor urut sekuensial.
  - Terproteksi pembatasan laju (*rate limiting*) `throttle:5,1` untuk mencegah serangan spam bot formulir.
- **Pelacakan Status Publik Terbuka di Web (`/helpdesk/status`):**
  - Masyarakat dapat memeriksa progres tindak lanjut aduan beserta catatan tanggapan resmi dari admin secara mandiri di halaman web cukup dengan memasukkan nomor tiket atau nomor telepon/WhatsApp yang didaftarkan tanpa perlu login akun (`throttle:15,1`).
- **Pusat Kendali Pengaduan Admin (`/admin/contacts`):**
  - Panel kurasi aduan berbasis web lengkap dengan indikator pesan belum dibaca (*unread badge*), filter kategori layanan, siklus status aduan (*Menunggu*, *Diproses*, *Selesai*, *Ditutup*), pengisian catatan tindak lanjut/tanggapan (`admin_notes`), serta fitur pencatatan tiket manual oleh petugas untuk merekap aduan dari saluran lain (tatap muka, telepon, email, atau media sosial).

## Dokumentasi Antarmuka & Verifikasi Lapangan
![Konsol Analisis Statistik Pengunjung](screenshots/09-statistik-pengunjung-admin.png)
*Gambar 4.1: Panel Administrator Analitik Pengunjung (/admin/visitors) lengkap dengan filter preset tanggal kustom, kategori perangkat, dan tombol ekspor Excel.*

![Pita Metrik Pengunjung di Footer Beranda](screenshots/10-footer-ribbon-statistik-pengunjung.png)
*Gambar 4.2: Sleek Ribbon Visitor Tracker di footer portal publik SiDAENG menampilkan data total kunjungan, hari ini, bulan ini, dan status online.*

![Pemeriksaan Status Tiket Pengaduan Publik](screenshots/11-helpdesk-status-tracking.png)
*Gambar 4.3: Halaman Publik Pelacakan Status Tiket Helpdesk (/helpdesk/status) dengan pencarian tiket #HD-YYMMDD-XXX dan nomor WhatsApp.*

![Pusat Kendali Pengaduan Helpdesk Admin](screenshots/12-admin-helpdesk-contact-messages.png)
*Gambar 4.4: Panel Pengelolaan Aduan Helpdesk (/admin/contact-messages) untuk tindak lanjut respon dan pembaruan siklus status aduan.*

---

**Catatan presenter:**
"Bapak, Ibu, dan rekan-rekan pengembang sekalian yang saya hormati, pilar ketiga berfokus pada observabilitas sistem melalui Modul Statistik Pengunjung dan penguatan akuntabilitas pelayanan publik melalui Layanan Helpdesk Terpadu.

Pada modul statistik pengunjung, tantangan rekayasa yang dihadapi adalah bagaimana memantau lalu lintas portal SiDAENG secara akurat tanpa melanggar privasi pengguna dan tanpa membebani performa basis data. Solusinya, saya merancang VisitorTrackerService yang melakukan hashing satu arah pada alamat IP dengan algoritma salted SHA-256. Dengan ip_hash ini, sistem dapat menghitung pengunjung unik harian secara presisi tanpa menyimpan alamat IP mentah pengguna.

Di sisi tampilan, data ini disajikan dalam dua level:
Pertama, widget Sleek Ribbon di footer portal publik dengan tata letak responsif dua kali dua di ponsel pintar, memperlihatkan transparansi statistik kunjungan kantor.
Kedua, konsol analitik mendalam pada panel admin di rute /admin/visitors. Di sini staf dapat memfilter lalu lintas berdasarkan tipe peramban, perangkat seluler, dan rentang tanggal kustom. Kami juga membangun eksportir mandiri SiteVisitorExcelExporter yang meng-generate berkas Excel OpenXML secara efisien tanpa modul pihak ketiga berbayar. Modul ini dikunci menggunakan role-based access control sehingga hanya akun Super Admin dan Admin yang memiliki izin akses.

Sementara itu, untuk penanganan pengaduan masyarakat dan permohonan informasi kedinasan, kami membangun modul Helpdesk mandiri berbasis web. Setiap pesan yang dikirim melalui formulir pengaduan di website akan diproses oleh HelpdeskController dan langsung diterbitkan nomor tiket resmi dengan format HD tahun bulan tanggal dan tiga digit urutan, contohnya HD-261019-001.

Seluruh proses pelacakan dan tanggapan berjalan penuh di atas web. Pelapor dapat memantau status penyelesaian tiket sekaligus membaca catatan tindak lanjut dari petugas secara mandiri di rute /helpdesk/status hanya dengan mengetikkan nomor tiket atau nomor kontak yang mereka daftarkan saat melapor. Di sisi admin (/admin/contacts), pengelola dapat memfilter kategori layanan, memperbarui siklus status penanganan aduan (Menunggu, Diproses, hingga Selesai), menuliskan tanggapan resmi pada tiket, serta mencatat tiket manual apabila ada pengaduan yang masuk melalui tatap muka atau saluran lainnya.

Sekarang, mari kita beralih ke pilar keempat: sebuah inovasi otomasi yang sangat krusial bagi balai, yaitu WhatsApp Gateway mandiri pada ekosistem PINISI 8."
