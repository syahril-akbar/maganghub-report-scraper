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

---

# Arsitektur Autentikasi Terpusat (OAuth2 SSO) & Integrasi Direktori Pegawai

## Arsitektur Identity Provider (IdP) & Protokol Akses
- **Fondasi OAuth2 Berbasis Laravel Passport (`/oauth/*`):**
  - Mengimplementasikan spesifikasi resmi *Authorization Code Grant with PKCE* sebagai gerbang identitas tunggal bagi seluruh ekosistem aplikasi satelit balai (DON'T FORGET, PINISI 8, SiArsip).
  - Konsol Manajemen Klien OAuth (`/admin/oauth-clients`): pembuatan kredensial `client_id` dan `client_secret`, regenerasi kunci rahasia secara atomik, dan pembatasan `redirect_uri` tanpa wildcard origin guna mitigasi celah kebocoran token (*open redirector*).
  - *First-Party Trusted Bypass:* Kolom basis data `is_first_party = true` pada tabel `oauth_clients` memungkinkan persetujuan otomatis (*silent auto-approval*) untuk aplikasi resmi internal balai tanpa menampilkan layar *prompt consent* yang membebani alur kerja aparatur.
- **Autentikasi Multi-Identitas & Keamanan Sesi:**
  - Login fleksibel mendukung input **NIP (Nomor Induk Pegawai)** 18 digit maupun alamat **Email Resmi Kedinasan** dengan proteksi *throttling rate-limit* (maksimal 5 percobaan gagal per menit).
  - Session cookie terisolasi dengan flag `SESSION_SECURE_COOKIE`, `HttpOnly`, dan proteksi `SameSite=Lax` untuk mencegah serangan Session Hijacking dan Cross-Site Scripting (XSS).

## Ekosistem API Pegawai & Sinkronisasi Lintas Aplikasi
- **Endpoint Identitas Terotorisasi (`GET /api/v1/sso/me`):**
  - Menerima Bearer Access Token dan mengembalikan struktur data aparatur komprehensif: `id`, `name`, `email`, `nip`, `jabatan`, `bagian`, `pangkat_gol`, status verifikasi, avatar URL, serta matriks `roles` dan `permissions` via scope token `roles`.
  - *Auto-Tracking Keterhubungan:* Setiap request valid otomatis memperbarui tabel `user_connected_apps` (`app_name`, `app_slug`, `last_login_at`) sehingga administrator dapat mengaudit jejak penggunaan sistem secara terpusat.
- **API Direktori Pegawai M2M (`GET /api/v1/sso/directory`):**
  - Komunikasi *Machine-to-Machine* terproteksi header autentikasi `X-Client-Id` dan `X-Client-Secret`.
  - Menyediakan pencarian cepat (*fuzzy query*) bank data aparatur balai untuk fasilitas pengisian otomatis (*auto-fill*) formulir kepanitiaan dan penugasan di aplikasi satelit tanpa perlu replikasi basis data manual.
- **Sinkronisasi Hak Akses Lintas Sistem (`POST /api/v1/sso/sync-app-access`):**
  - Mekanisme sinkronisasi dua arah untuk mencatat status aktivasi dan peranan pengguna pada aplikasi satelit kembali ke SiDAENG sebagai *single source of truth*.

## Dokumentasi Antarmuka & Verifikasi Teknis
![Halaman Login Multi-Identitas Email atau NIP](screenshots/01-login-sso-multi-identity.png)
*Gambar 2.1: Gerbang Autentikasi Multi-Identitas SiDAENG mendukung login via NIP 18 digit dan Email Kedinasan dengan proteksi rate limiting.*

![Konsol Manajemen Klien OAuth 2.0](screenshots/03-sso-oauth-clients.png)
*Gambar 2.2: Konsol Manajemen Klien OAuth 2.0 Laravel Passport (/admin/oauth-clients) dengan pengaturan is_first_party, regenerasi secret atomik, dan redirect URI terisolasi.*

---

**Catatan presenter:**
"Bapak, Ibu, dan rekan-rekan pengembang sekalian yang saya hormati, pilar utama dalam modernisasi arsitektur perangkat lunak balai pada bulan ini adalah penyediaan fondasi identitas tunggal atau Identity Provider melalui Single Sign-On berbasis OAuth2.

Sebelum sistem ini dibangun, setiap aplikasi di balai—seperti SiDAENG dan DON'T FORGET—memiliki tabel pengguna masing-masing. Hal ini menimbulkan duplikasi akun, inkonsistensi data kepegawaian saat ada mutasi jabatan, dan kerentanan keamanan akibat banyaknya kata sandi yang harus diingat aparatur.

Untuk memecahkan masalah arsitektur tersebut, saya membangun IdP terpusat pada SiDAENG menggunakan pustaka Laravel Passport. Kami menerapkan standar Authorization Code Grant yang aman. Pada tabel oauth_clients, saya menambahkan flag is_first_party. Tujuannya adalah memberikan silent auto-approval untuk aplikasi internal balai, sehingga pegawai yang sudah login di SiDAENG tidak lagi disuguhkan pop-up izin akses pihak ketiga, melainkan langsung dialihkan mulus ke aplikasi tujuan.

Dari sisi otentikasi pengguna, sistem mendukung login multi-identitas. Pengguna dapat masuk menggunakan NIP 18 digit maupun alamat email. Saat aplikasi klien menukar kode otorisasi dengan access token di rute /oauth/token, aplikasi klien dapat memanggil endpoint /api/v1/sso/me. Payload respons tidak hanya membawa nama dan email, melainkan data kedinasan lengkap seperti NIP, unit kerja, pangkat, golongan, hingga matriks Spatie Permission. Di saat yang sama, controller secara otomatis mencatat jejak login ke tabel user_connected_apps untuk kebutuhan audit trail.

Selain itu, kami juga merilis endpoint Machine-to-Machine /api/v1/sso/directory yang diamankan dengan header X-Client-Id dan X-Client-Secret. Endpoint ini memungkinkan aplikasi seperti PINISI atau DON'T FORGET melakukan pencarian instan ke bank data pegawai SiDAENG saat menyusun panitia pelatihan, mencegah desinkronisasi data pegawai secara permanen.

Selanjutnya, mari kita tinjau pilar kedua: digitalisasi operasional Pos Keamanan, Buku Tamu digital mandiri, dan penerapan Progressive Web App."

---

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

---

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

---

# 5. Otomasi Notifikasi WhatsApp Gateway PINISI 8 (Self-Hosted Baileys Bot)

## Arsitektur Microservice Mandiri & Konsol Kendali 7 Tab (`/sistem/wa-gateway`)
- **Daemon Service 100% Mandiri (Self-Hosted Baileys Multi-Device):**
  - Mengeliminasi biaya langganan pihak ketiga dengan membangun microservice *stateless* berbasis **Node.js 22**, **Express 4**, dan `@whiskeysockets/baileys` pada `whatsapp-service/server.js` yang hanya *listen* di jaringan lokal `127.0.0.1:3001`.
  - Komunikasi dari Laravel (`BaileysClient`, *timeout* 4 detik) diamankan menggunakan header autentikasi `X-Service-Secret`, sedangkan kredensial sesi perangkat tertaut (*Linked Devices*) diisolasi pada direktori `whatsapp-service/session/` (izin `0700`).
  - **Desain Outbound-Only & Khusus Grup (`@g.us`):** Bot dikonfigurasi satu arah (`shouldIgnoreJid: () => true`, tidak membaca/membalas pesan masuk) dan hanya melayani pengiriman ke JID Grup WhatsApp (`@g.us`); nomor pribadi ditolak demi keamanan dan ketertiban komunikasi kedinasan.
- **Pengawas Proses (`ProcessManager`) & Antarmuka Administrasi 7 Tab (Role `sistem`):**
  - Dikendalikan penuh melalui browser pada rute `/sistem/wa-gateway` (`middleware('can:sistem')`) dengan pencatatan jejak audit ke tabel `log_aktivitas`:
    1. **Kontrol Engine & CLI:** Aksi *Start/Stop/Restart* daemon (`storage/app/wa-service.pid`), cek dependensi Node/Baileys, eksekusi `npm install/update`, dan *live console* (`storage/logs/wa-service.log`) dengan sensor otomatis `***REDACTED_SECRET***`.
    2. **Sesi QR & Perangkat:** Pemantauan status socket (`connected`, `waiting_qr`, `connecting`, `disconnected`), pemindaian QR Code, *Segarkan Sesi*, serta *Putus Sesi (Logout)* dengan pemulihan koneksi otomatis tiap 4 detik.
    3. **Pemetaan Grup WA:** Fitur *auto-join* grup melalui tautan undangan (`https://chat.whatsapp.com/...`) ke Grup Penyelenggara (`wa_settings.admin_group_jid`) maupun Grup Kelas Peserta (`pelatihans.wa_group_jid`, terintegrasi pula dengan fitur `wa-sync` di `/admin/kelola`).
    4. **Template Pesan Dinamis:** Editor `WaTemplate` berformat WhatsApp (`*tebal*`), *chip* penyisip variabel dinamis, dan simulasi pratinjau gelembung *chat*.
    5. **Scheduler & Anti-Spam:** Pengaturan *Master Switch* (`is_enabled`), JID grup internal penyelenggara, jeda *cooldown*, serta rentang Jam Hening WITA.
    6. **Outbox & Delivery Log:** Riwayat pengiriman (`wa_logs`), filter status (*success/failed*) & sasaran, fitur **Kirim Ulang** (`retry_count`), serta pembersihan otomatis/manual log > 30 hari.
    7. **Uji Coba Langsung:** Pengiriman pesan uji (`DIRECT_TEST_MESSAGE`) ke grup penyelenggara, grup pelatihan, atau JID grup kustom.

## Logika Bisnis Dispatcher, 11 Katalog Trigger, & Proteksi Anti-Spam
- **Dua Sasaran Grup & 11 Katalog Trigger Resmi (`WhatsAppDispatcher` & `NotificationService`):**
  - **Sasaran Penyelenggara (`admin_group_jid` — 9 Trigger):** Peringatan status pelatihan merah/kuning (`WARNING_STATUS`), arahan eskalasi Kepala Balai (`ARAHAN_KEPALA_BALAI`), instruksi tindak lanjut Kasi Penyelenggaraan (`KEPUTUSAN_ESKALASI`), unggah bukti dukung (`BUKTI_UPLOADED`), perubahan tahapan checklist (`CHECKLIST_TOGGLED`), penugasan PIC (`PIC_DISPOSISI`), pengingat jatuh tempo checklist H-0/overdue kritis (`REMINDER_TENGGAT`), milestone persiapan H-15/H-7/H-3/H-1 (`MILESTONE_BERKALA`), dan penugasan pengajar (`PENGAJAR_ASSIGNED`).
  - **Sasaran Peserta (`pelatihans.wa_group_jid` — 2 Trigger via `/admin/kelola`):** Broadcast informasi pembukaan kelas (`PESERTA_PEMBUKAAN`) dan pengingat evaluasi portal KLOP Kementerian PU (`PESERTA_EVALUASI_KLOP`).
- **Penjadwalan Cron Harian & Proteksi Pengiriman Berlapis:**
  - **Cron Terjadwal (`notifikasi:otomatis`):** Berjalan otomatis setiap pukul `08:00` WITA untuk memeriksa milestone pelatihan dan tenggat checklist, serta pukul `03:00` WITA untuk membersihkan riwayat `wa_logs` yang berusia lebih dari 30 hari.
  - **Fail-Safe Sinkron:** Eksekusi pengiriman dibungkus penanganan eksepsi aman sehingga kendala jaringan/socket WhatsApp tidak pernah menggagalkan transaksi utama pengguna di aplikasi.
  - **Master Switch & Jam Hening (*Quiet Hours*):** Menahan/melewati pengiriman otomatis di luar jam kerja dinas (mis. rentang `21:00–07:00` WITA) guna menjaga etika komunikasi kedinasan.
  - **Deduplikasi Harian & Cooldown Debounce:** Mencegah pengiriman ganda pada hari yang sama untuk `MILESTONE_BERKALA`, `WARNING_STATUS`, dan `REMINDER_TENGGAT`, serta menerapkan jeda minimal `max(10, cooldown_min)` detik pada aksi `CHECKLIST_TOGGLED` dan `BUKTI_UPLOADED`.
- **Variabel Dinamis Kontekstual & Pengujian Otomatis:**
  - Mendukung substitusi variabel pelatihan, tahapan, eskalasi, pengajar, dan tautan langsung (`{nama_pelatihan}`, `{kode_pelatihan}`, `{status_pelatihan}`, `{nama_tahapan}`, `{tenggat}`, `{h_sisa}`, `{pic_nama}`, `{milestone}`, `{pending_count}`, `{link_checklist}`, `{link_kendali}`, `{link_klop}`), serta telah teruji melalui **15 pengujian fitur otomatis** (`tests/Feature/WaGatewayFeatureTest.php`).

> **Slot foto dokumentasi:** Tangkapan layar dasbor pengelolaan 7 tab WhatsApp Gateway PINISI 8 (`/sistem/wa-gateway`), status *Daemon Running* pada microservice Baileys port 3001, serta pratinjau template pesan pengingat grup penyelenggara dan peserta.

---

**Catatan presenter:**
"Selamat pagi Bapak, Ibu, dan teman-teman sekalian yang saya hormati. Selanjutnya pada pilar keempat, saya akan memaparkan implementasi fitur otomasi notifikasi pada aplikasi PINISI 8, yaitu modul WhatsApp Gateway mandiri berbasis Baileys Multi-Device.

Dalam penyelenggaraan pelatihan di Balai Pengembangan Kompetensi PU Wilayah VIII Makassar, koordinasi persiapan panitia dan penyampaian informasi kepada peserta memerlukan saluran komunikasi yang cepat dan terpusat. Agar balai tidak bergantung pada layanan WhatsApp API pihak ketiga yang berbiaya langganan bulanan, kami membangun microservice mandiri menggunakan Node.js 22 dan Baileys yang berjalan secara lokal di port 3001 serta hanya menerima instruksi internal dari Laravel melalui header rahasia X-Service-Secret.

Secara desain keamanan, gateway ini bersifat outbound-only atau satu arah, sehingga bot mengabaikan seluruh pesan masuk dan hanya mengirimkan pesan ke grup WhatsApp resmi berakhiran @g.us, bukan ke nomor pribadi. Sasaran pengirimannya terbagi menjadi dua kelompok:
Pertama, Grup Internal Penyelenggara untuk sembilan pemicu otomatis, meliputi peringatan status pelatihan merah atau kuning, arahan eskalasi Kepala Balai, instruksi Kasi Penyelenggaraan, unggah bukti dukung, perubahan tahapan checklist, disposisi PIC, penugasan pengajar, pengingat tenggat checklist hari-H, serta pengingat milestone H-15, H-7, H-3, dan H-1.
Kedua, Grup Peserta per kelas pelatihan yang terhubung melalui modul Kelola untuk menyiarkan informasi pembukaan kelas serta pengingat pengisian evaluasi pada portal KLOP Kementerian PU.

Seluruh operasional bot dikendalikan langsung dari browser melalui halaman khusus role sistem di rute /sistem/wa-gateway yang terdiri atas tujuh tab terpadu: mulai dari kontrol start, stop, restart daemon dan live console log, pemindaian QR Code perangkat tertaut, fitur auto-join grup via tautan undangan WhatsApp, editor sebelas template pesan dinamis dengan pratinjau gelembung chat, pengaturan anti-spam, riwayat outbox dengan fitur kirim ulang, hingga panel uji coba langsung.

Di lapisan aturan bisnis, WhatsAppDispatcher dilengkapi proteksi berlapis yang bersifat fail-safe agar gangguan koneksi WhatsApp tidak pernah menggagalkan aksi pengguna di aplikasi utama. Selain itu, terdapat fitur Master Switch dan Jam Hening agar bot tidak mengirim notifikasi otomatis di luar jam kerja, mekanisme Deduplikasi Harian pada tabel wa_logs agar pengingat milestone atau tenggat tidak terkirim ganda di hari yang sama, serta Cooldown Debounce minimal sepuluh detik untuk mencegah rentetan pesan beruntun saat panitia memperbarui checklist secara cepat. Seluruh alur ini juga telah diverifikasi melalui lima belas pengujian otomatis pada WaGatewayFeatureTest.

Selanjutnya, mari kita beralih ke bagian penutup mengenai penugasan khusus migrasi cloud Drive PU, dukungan operasional kegiatan balai, dan penguatan keandalan sistem."

---

# Penugasan Khusus: Migrasi OneDrive ke Drive PU & Backup Email M365

## Matriks Kontribusi Strategis & Penguatan Infrastruktur Kedinasan
| Rumpun Penugasan | Lingkup / Sistem Terkait | Uraian Aktivitas & Konfigurasi Teknis | Output & Dampak Nyata bagi Balai |
| :--- | :--- | :--- | :--- |
| **Migrasi Cloud Drive PU** | Portal Kolaborasi (`kolaborasi.pu.go.id`), Drive PU (`drive.pu.go.id`), & Nextcloud Desktop | Penyusunan *Panduan Pindahkan File OneDrive ke Drive PU (v1.1)* & pendampingan pegawai melalui **Cara A (Browser, <5 GB)** serta **Cara B (Nextcloud Desktop, data besar)** dengan fitur *Virtual Files*, *Always keep on this device*, dan *Free up space*. | Kedaulatan arsip kerja pegawai di server kementerian (kuota 10 GB/pegawai) terjamin dengan centang hijau sinkronisasi tanpa memenuhi memori laptop. |
| **Backup Email M365** | Microsoft 365 (`@pu.go.id`) & Mozilla Thunderbird | Penyusunan *Panduan Backup Email Microsoft 365 ke Laptop dengan Thunderbird (v1.1)* & pendampingan konfigurasi manual **IMAP (`outlook.office365.com:993`, SSL/TLS, OAuth2)** & **SMTP (`smtp.office365.com:587`, STARTTLS, OAuth2)**, *Subscribe* folder, fitur **Salin Ke** `Folder Lokal/backup mail`, hingga salin `Local Folders` ke flashdisk. | Seluruh kotak masuk, pesan terkirim, dan arsip surel kedinasan tersimpan utuh secara luring (*offline*) beserta cadangan fisik kedua sebelum masa lisensi M365 berakhir. |
| **Operasional & Keandalan** | Multimedia Balai, Server Fisik, & Web Security | Operator teknis multimedia pelatihan/evaluasi MagangHub, konfigurasi *autostart power recovery* (BIOS & OS), pertahanan biner anti-RCE, sanitasi anti-XSS, dan 275+ automated tests. | Acara kedinasan berjalan lancar, server balai pulih mandiri pasca pemadaman listrik, dan keamanan aplikasi terjamin 100%. |

## Uraian Teknis Panduan & Pendampingan Pegawai

### 1. Migrasi File Kerja OneDrive ke Drive PU (`drive.pu.go.id`)
- **Persiapan Folder `OneDrive-PUPR`:** Memastikan akun Microsoft 365 (`@pu.go.id`) tersinkron di File Explorer sebelum pemindahan dilakukan menggunakan metode **Salin (Copy-Paste)** agar berkas asli di OneDrive tetap aman selama verifikasi.
- **Dua Metode Pemindahan Sesuai Kapasitas:**
  - **Cara A — Lewat Browser (`< 5 GB`):** Akses SSO via `kolaborasi.pu.go.id` -> menu Drive -> `+ Baru` -> `Upload folders` / `Unggah berkas` tanpa instalasi aplikasi tambahan.
  - **Cara B — Lewat Aplikasi Nextcloud Desktop (Data Besar / Banyak Folder, Lanjut Otomatis):** Login SSO di browser lebih dulu, hubungkan server `https://drive.pu.go.id` menggunakan metode **Copy link** (menghindari nyasar ke browser default yang belum login SSO), aktifkan **Virtual files**, unduh berkas OneDrive via *Always keep on this device*, salin ke folder Nextcloud hingga berstatus **centang hijau**, lalu jalankan **Free up space** untuk mengosongkan kembali ruang penyimpanan laptop.

### 2. Pencadangan Email Microsoft 365 ke Laptop via Mozilla Thunderbird
- **Konfigurasi Server Manual (`EDIT KONFIGURASI`):** Mengabaikan deteksi otomatis (`mail.pu.go.id`) dan menyetel server masuk **IMAP `outlook.office365.com` (Port 993, SSL/TLS, OAuth2)** serta server keluar **SMTP `smtp.office365.com` (Port 587, STARTTLS, OAuth2)**, dilanjutkan fitur **Berlangganan (Subscribe)** agar seluruh folder (*Terkirim*, *Archive*, dan folder kustom) tampil lengkap.
- **Penyalinan Aman ke Folder Lokal & Cadangan Eksternal:** Membuat struktur `Folder Lokal -> backup mail` beserta subfolder (*kotak masuk*, *terkirim*, *archive*), menyalin pesan menggunakan aksi **Salin Ke** (bukan *Pindahkan Ke*), mencocokkan kesamaan jumlah pesan, lalu menyalin direktori profil `Mail\Local Folders` (`backup mail.sbd`) ke flashdisk/hard disk eksternal sebagai cadangan kedua yang dapat dibaca tanpa internet.

### 3. Dukungan Operasional Multimedia & Penguatan Keandalan Server Balai
- **Fasilitasi Kegiatan & Pemulihan Mandiri Server:** Mendukung operasional audio-visual dan jaringan pada kegiatan pelatihan balai, menyetel *autostart power recovery* BIOS/OS pada server fisik, serta mengawal stabilitas keamanan portal melalui 275 pengujian otomatis.

> **Slot foto dokumentasi:** Foto pendampingan migrasi Drive PU di meja kerja pegawai Seksi Penyelenggaraan, dokumentasi operator teknis pembukaan pelatihan, dan terminal verifikasi kelulusan 275 automated tests.

---

**Catatan presenter:**
"Sebagai penutup pada Slide ke-8, saya menyusun dua panduan teknis resmi sekaligus mendampingi pegawai secara langsung terkait peralihan layanan Microsoft 365 ke penyimpanan internal Kementerian PU.

Pertama, terkait pemindahan berkas kerja dari OneDrive ke Drive PU di drive.pu.go.id yang memiliki kuota 10 GB per pegawai, kami menyiapkan dua cara sesuai ukuran data pegawai:
- Cara A lewat Browser: Untuk berkas di bawah 5 GB, pegawai cukup login SSO di kolaborasi.pu.go.id lalu unggah folder langsung lewat browser tanpa instal aplikasi.
- Cara B lewat Aplikasi Nextcloud Desktop: Untuk data besar dan banyak folder, kami menggunakan fitur Virtual Files dan Free up space. Pegawai dapat menyalin seluruh folder kerja OneDrive ke Drive PU hingga bertanda centang hijau—artinya sudah tersimpan aman di server PU—lalu mengosongkan kembali ruang hard disk laptop tanpa menghapus file di cloud.

Kedua, untuk mengamankan arsip surat elektronik kedinasan @pu.go.id sebelum masa lisensi M365 berakhir, kami mendampingi pencadangan email ke laptop menggunakan aplikasi Mozilla Thunderbird:
- Secara teknis, karena deteksi otomatis mengarah ke server lama, kami menyetel konfigurasi manual ke server Office 365 menggunakan protokol IMAP port 993 SSL/TLS dan SMTP port 587 STARTTLS dengan autentikasi OAuth2, serta mengaktifkan fitur Subscribe agar seluruh folder tampil lengkap.
- Secara operasional, seluruh isi Kotak Masuk, Pesan Terkirim, dan Arsip disalin menggunakan menu Salin Ke menuju Folder Lokal backup mail di laptop hingga jumlah pesannya cocok, lalu folder arsip lokalnya disalin lagi ke flashdisk sebagai cadangan kedua yang tetap bisa dibuka kapan saja meskipun tanpa internet.

Demikian pemaparan Laporan Bulanan Magang Periode ke-3 ini saya sampaikan. Terima kasih atas perhatian Bapak, Ibu, dan rekan-rekan sekalian. Waktu saya kembalikan untuk sesi diskusi dan tanya jawab."
