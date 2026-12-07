# Dashboard Utama & Tata Kelola Hak Akses Pengguna (RBAC)

## Pusat Kendali, Autentikasi Terpadu, dan Hirarki Peran Kedinasan
- **Pintu Masuk Terpadu Administrator (Gerbang Autentikasi `/login`):**
  - Gerbang masuk tunggal resmi berstandar visual Kementerian PU (*split-screen layout* responsif).
  - Dilengkapi sistem proteksi session cookie terenkripsi (`SESSION_SECURE_COOKIE`), token CSRF, *rate limiting / throttling* pencegah brute-force, dan toggle visibilitas sandi.
- **Pusat Kendali Beranda Dashboard & Navigasi Terstruktur (`/admin`):**
  - Penyajian seketika metrik operasional harian: postingan berita (draf vs terbit), dokumen regulasi, agenda pelatihan, album galeri, hero banner, serta status linktree aktif.
  - Bilah utilitas cerdas (*topbar*): pencarian cepat (*quick search Ctrl+K*), sakelar mode gelap/terang, dan tombol peninjauan langsung situs publik.
  - Struktur menu navigasi 4 kluster kedinasan: **Konten** (Warta, Galeri, TV Media), **Struktur & Interaksi** (Menu, FAQ, Helpdesk, Linktree), **Portal** (Aplikasi & Health Check), serta **Sistem** (Profil Balai, Log Audit, Manajemen Pengguna).
- **Arsitektur Matriks Hak Akses Berjenjang (*Role-Based Access Control / RBAC*):**
  - Mengintegrasikan Spatie Laravel Permission dan *Laravel Authorization Policies* untuk menjamin integritas data, kepatuhan birokrasi, dan akuntabilitas audit:

| Peran (Role) | Ruang Lingkup Otoritas | Fitur Eksklusif & Batasan Keamanan |
| :--- | :--- | :--- |
| **Super Admin (`super_admin`)** | Tata kelola teknis & konfigurasi global | Bypass seluruh policy, kelola settings, audit log, kebal penghapusan (*lockout prevention*) |
| **Administrator (`admin`)** | Pengelolaan operasional modul CMS | Manajemen penuh warta, tv signage, linktree, buku tamu, & akun staf (dilarang ubah Super Admin) |
| **Editor (`editor`)** | Kurasi editorial & peninjauan warta | Validasi, revisi, dan publikasi artikel serta galeri foto (tanpa akses akun & sistem) |
| **Author (`author`)** | Penyusunan konten & naskah berita | Input draf warta kegiatan balai dan usulan materi pelatihan |

## Bukti Visual Implementasi Riil

![Pintu Masuk Terpadu Autentikasi Administrator SiDAENG](screenshots/00-admin-login.png)
*(Tangkapan layar faktual gerbang masuk terpadu /login: tata letak split-screen resmi PU, sistem proteksi session cookie, validasi email dan kata sandi)*

![Dashboard Utama Admin CMS SiDAENG](screenshots/01-admin-dashboard.png)
*(Tangkapan layar faktual antarmuka Dashboard Admin CMS SiDAENG: struktur sidebar lengkap 4 kluster, bilah navigasi atas, kartu statistik publikasi, dan widget ringkasan)*

![Matriks Hak Akses dan Manajemen Pengguna CMS SiDAENG](screenshots/01-admin-users-roles-matrix.png)
*(Tangkapan layar faktual modul /admin/users: tabel daftar pengguna lengkap dengan badge status peran Spatie Permission, filter pencarian hirarki wewenang, dan indikator proteksi akun)*

![Formulir Penugasan Peran Pengguna Baru](screenshots/01-admin-users-create-role-assign.png)
*(Tangkapan layar faktual formulir /admin/users/create: antarmuka pemilihan peran pengguna baru dengan panel penjelasan hak akses dan validasi wewenang hirarkis)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, pondasi utama dari keamanan dan keandalan tata kelola portal SiDAENG terletak pada arsitektur autentikasi terpusat dan manajemen hak akses pengguna berbasis peran atau Role-Based Access Control.

Pada layar pertama, kita dapat menyaksikan Pintu Masuk Terpadu Administrator di rute /login. Halaman ini dirancang menggunakan standar desain modern Kementerian PU berformat split-screen responsif. Dari sisi rekayasa keamanan, gerbang ini telah dilengkapi proteksi secure cookie, validasi token CSRF, serta pembatasan laju percobaan akses untuk mencegah ancaman brute-force.

Setelah kredensial terverifikasi, pengguna diarahkan ke beranda Dashboard Utama. Di sinilah pusat kendali operasional harian berada. Staf pengelola langsung disajikan kartu statistik realtime—mencakup status postingan feed, berkas dokumen publik, agenda diklat mendatang, galeri foto, hingga status linktree aktif. Di sisi kiri, sidebar terorganisir rapi dalam empat kluster kerja: Kelompok Konten, Struktur & Interaksi, Portal, serta Kelompok Sistem. Bilah atas atau topbar juga dilengkapi utilitas cerdas seperti pencarian cepat, toggle mode gelap/terang, dan tombol peninjauan langsung situs publik.

Hal mendasar yang ingin saya garis bawahi pada periode ini adalah implementasi Matriks Hak Akses Berjenjang pada modul Manajemen Pengguna. Sistem ini membagi wewenang ke dalam empat peran kedinasan yang sangat terukur:
Pertama, Super Admin, memegang otoritas penuh atas konfigurasi teknis sistem, log audit, dan pengaturan global, dengan mekanisme pengamanan anti-lockout sehingga akun ini kebal dari penghapusan.
Kedua, Administrator, bertindak sebagai pengelola operasional seluruh modul konten dan staf teknis, namun secara tegas dibatasi oleh policy agar tidak dapat menyentuh atau menghapus akun Super Admin.
Ketiga, Editor, bertugas mengurasi naskah artikel, kategori, dan dokumentasi foto sebelum dipublikasikan ke masyarakat.
Dan keempat, Author, yaitu staf pembuat draf materi berita kegiatan balai.

Dengan pembagian peran dan pembatasan wewenang yang rigid ini, keamanan data balai terjamin, integritas alur kerja operasional terjaga, dan akuntabilitas setiap petugas dapat diaudit secara transparan. Dari fondasi tata kelola yang kokoh ini, perkenankan saya melanjutkan pemaparan ke modul-modul fungsional yang telah saya tuntaskan, dimulai dari pengelolaan artikel postingan dan integrasi feed media sosial."

---

# Modul Publikasi Postingan Berita & Feed Gaya Instagram

## Otomasi Alur Publikasi dari Media Sosial (`/admin/articles`)
- **Tabel Manajemen & Filter Cepat Postingan:**
  - Penyaringan berbasis status publikasi (*Semua Status*, *Terbit*, *Draf*) dan kategori berita.
  - Tab cakupan (*Semua Postingan* vs *Postingan Saya*) untuk kemudahan kurasi antar-kontributor.
  - Fitur pencarian multi-kolom instan yang memindai judul berita, cuplikan narasi, nama lokasi, dan slug URL.
- **Penarik Konten Otomatis dari Instagram (*Instagram Scraper Engine*):**
  - Staf cukup menempelkan tautan URL postingan feed atau reels Instagram resmi (`https://www.instagram.com/p/...` atau `/reel/...`).
  - Tombol **⚡ Tarik Otomatis** menyerap seluruh aset secara mandiri: mengunduh foto berseri (*carousel*), berkas video, tanggal terbit, teks narasi lengkap, serta menentukan rasio aspek secara otomatis tanpa entri manual.
  - Tersedia tombol utilitas **Periksa & Update Tools** untuk memvalidasi keandalan scraper backend.
- **Penyesuaian 4 Format Rasio Aspek & Pemotong Gambar (*Image Cropper*):**
  - Pilihan rasio instan: **4:5 Feed IG (Potret)**, **9:16 Reels IG (Vertikal)**, **1:1 Persegi (Square)**, dan **16:9 Lanskap (Widescreen)**.
  - Terintegrasi modul pemotong foto (*Cropper canvas modal*) dengan kendali rotasi, zoom, geser, dan kunci aspek rasio agar materi visual kedinasan tidak terpotong saat dipublikasikan.
- **Editor Narasi, Rekomendasi Tagar, & Sematan Prioritas (*Pin*):**
  - Kotak penulisan caption terhubung dengan tombol pintas rekomendasi tagar resmi (#Bapekom8, #KemenPU, #PelatihanPU, #Makassar, #SigapMembangunNegeri, #SDMTerkemuka).
  - Kolom penetapan lokasi kegiatan, multi-kategori, dan sakelar status (*Publikasikan Langsung* / *Simpan Draf*).
  - Opsi **Pin Postingan di Beranda (Headline)** untuk menyematkan maklumat penting pimpinan agar selalu berada di posisi terdepan.
- **Pratinjau Interaktif Layar Ponsel (*Live Smartphone Preview*):**
  - Panel simulasi ponsel di sisi kanan formulir yang memperlihatkan hasil akhir tata letak secara seketika (*real-time*).
  - Dilengkapi tombol sakelar tampilan visual **Fit Utuh** vs **Penuh (Cover)** untuk memastikan kesempurnaan presentasi visual sebelum disimpan.

## Dokumentasi Tampilan Sub-Fitur Faktual
![Tabel Manajemen dan Filter Postingan Admin](screenshots/02-admin-articles-list.png)
*(Sub-Fitur 1: Tabel pengelolaan postingan `/admin/articles` dengan bilah pencarian, filter status terbit/draf, filter kategori, dan rekap jumlah data)*

![Formulir Penarik Otomatis Instagram dan Smartphone Preview](screenshots/03-admin-articles-create-form.png)
*(Sub-Fitur 2 & 3: Formulir pembuatan postingan `/admin/articles/create` dilengkapi mesin impor URL Instagram otomatis, selektor aspek rasio 4:5/9:16/1:1/16:9, rekomendasi tagar, dan Live Smartphone Preview interaktif)*

![Tampilan Publik Feed Instagram SiDAENG](screenshots/feed-instagram-public.png)
*(Sub-Fitur 4: Tampilan feed galeri kegiatan responsif 3-kolom pada portal publik SiDAENG yang diserap langsung oleh masyarakat)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, modul spesifik pertama yang saya kembangkan secara mendalam adalah pengelolaan publikasi warta dan kegiatan kedinasan melalui menu admin articles.

Dalam operasional kehumasan balai, kendala yang sering terjadi adalah lambatnya pembaruan berita di website resmi karena staf harus memindahkan konten satu per satu dari media sosial ke CMS. Untuk mengatasi kendala ini, saya merancang dan mengimplementasikan serangkaian sub-fitur otomasi yang saling terintegrasi:

Sub-fitur pertama adalah Tabel Manajemen Postingan dengan sistem pencarian dan filter cepat berdasarkan status terbit, draf, maupun kategori kegiatan. Di sini petugas dapat memantau seluruh artikel balai secara terorganisir.

Sub-fitur kedua adalah Mesin Penarik Otomatis Instagram. Pengelola hanya perlu menempelkan satu tautan URL postingan feed atau reels Instagram resmi Balai ke dalam kolom yang tersedia, lalu menekan tombol Tarik Otomatis. Sistem secara mandiri akan mengunduh seluruh album foto carousel, media video, narasi kegiatan, tanggal rilis, hingga lokasi kegiatan dalam hitungan detik.

Sub-fitur ketiga adalah Format Aspek Rasio dan Pemotong Gambar Terpadu. Kami menyediakan empat standar rasio tampilan: 4 banding 5 untuk feed potret, 9 banding 16 untuk reels vertikal, 1 banding 1 untuk persegi, dan 16 banding 9 untuk layar lebar, lengkap dengan alat pemotong foto Cropper berbasis peramban agar tidak ada bagian penting infografis yang terpotong.

Sub-fitur keempat mencakup editor caption yang telah dilengkapi tombol rekomendasi tagar kedinasan Kementerian PU, opsi penetapan draf atau terbit, serta fitur sematan pin prioritas di halaman depan. Dan sub-fitur kelima adalah Live Smartphone Preview di sisi kanan formulir, sehingga staf dapat melihat persis bagaimana postingan tersebut akan tampil di layar ponsel masyarakat bahkan sebelum tombol simpan ditekan.

Hasil akhirnya dapat kita lihat pada tangkapan layar publik feed 3-kolom di portal SiDAENG yang sangat modern, ringan, dan nyaman diakses oleh seluruh aparatur sipil negara maupun masyarakat umum."

---

# Modul TV Media Digital Signage

## Media Informasi Display Lobi Terpadu (`/admin/tv-media`)
- **Pilihan Fleksibel Tata Letak Layar (*Display Layout Mode*):**
  - **Split-Screen (Multi-Panel) 68% : 32%:** Format standar lobi kantor yang menampilkan pemutar video utama di sebelah kiri (68%) berdampingan dengan rotasi widget agenda dan infografis di sebelah kanan (32%).
  - **Fullscreen Video (100% Layar):** Menampilkan video atau siaran penting secara penuh tanpa distraksi panel samping.
  - **Slide Banner & Infografis:** Bergantian menampilkan materi poster kedinasan secara otomatis.
- **Dukungan Multi-Sumber Media & Kebijakan Audio Cerdas:**
  - Mendukung video **YouTube** (video satuan, playlist, atau siaran live), **Google Drive Video** dengan *seamless auto-loop*, **Live Stream Webcast HLS (.m3u8)**, serta file **Video MP4 Lokal**.
  - Opsi *Mute Suara* bawaan untuk memenuhi kebijakan autoplay peramban modern (*browser autoplay security policy*).
- **Header Kustom & Jam Digital Terintegrasi:**
  - Teks sambutan instansi, sub-judul SiDAENG, serta penunjuk jam dan tanggal digital real-time berstandar Waktu Indonesia Tengah (WITA).
- **Panel Dinamis Samping (*Sidebar Widget*) & Teks Berjalan (*Running Text*):**
  - Widget agenda pelatihan aktif dengan durasi rotasi otomatis yang dapat dikonfigurasi (default 12 detik).
  - Teks berjalan (*News Ticker*) di bagian bawah layar yang menggabungkan pesan khusus balai dengan warta portal website, dilengkapi kendali kecepatan laju (lambat/sedang/cepat).
- **Sinkronisasi Otomatis Tanpa Sentuh (*Smart Heartbeat 30 Detik*):**
  - Layar display TV di lobi melakukan pengecekan berkala (*polling*) setiap 30 detik ke server. Begitu pengelola memperbarui data di admin, layar TV langsung menyesuaikan tayangan secara otomatis tanpa perlu restart browser atau sentuhan manual pada perangkat TV.
- **Jadwal Shalat Digital Hisab Kemenag & Redam Suara Adzan (*Auto-Mute*):**
  - Perhitungan waktu shalat digital berbasis hisab astronomi koordinat Kota Makassar (-5.1477, 119.4327) dengan koreksi waktu ihtiyat (+2 menit).
  - Penanda waktu shalat di header dan sidebar, dilengkapi fitur peredam suara video otomatis (*auto-mute*) selama 10 menit saat kumandang adzan tiba.
- **Penjadwalan Siaran & Mode Siaga Hemat Daya (*Power Saving Schedule*):**
  - Pengaturan jam operasional siaran (07.30 - 17.00 WITA) yang secara otomatis beralih ke mode siaga jam di luar jam kantor guna memperpanjang usia pakai panel monitor TV lobi.

## Dokumentasi Tampilan Sub-Fitur Faktual
![Panel Konfigurasi TV Media Bagian Atas](screenshots/04-admin-tv-media-config.png)
*(Sub-Fitur 1 & 2: Panel admin `/admin/tv-media` untuk konfigurasi layout Split-Screen 68:32/Fullscreen, integrasi multi-sumber YouTube/Drive/HLS/MP4, audio policy, dan kustomisasi header)*

![Panel Jadwal Shalat Digital dan Heartbeat TV](screenshots/04-admin-tv-media-prayer-schedule.png)
*(Sub-Fitur 3 & 4: Pengaturan hisab jadwal shalat astronomi Kemenag WITA, Smart Heartbeat 30 detik auto-sync, auto-mute adzan, dan jam operasional siaran hemat daya)*

![Tampilan Siaran TV Media Digital Signage](screenshots/tv-media-public.png)
*(Sub-Fitur 5: Tampilan layar siaran live di `/tv-media` lobi kantor: video split-screen, agenda pelatihan, news ticker bergerak, dan waktu shalat WITA)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, inovasi kedua yang saya bangun secara menyeluruh adalah modul TV Media Digital Signage yang dikhususkan untuk layar monitor informasi publik di lobi dan area tunggu kantor Balai.

Tantangan utama yang kami selesaikan pada modul ini adalah menghilangkan ketergantungan kantor terhadap software digital signage pihak ketiga yang berbayar atau rumit dioperasikan. Di dalam panel admin `/admin/tv-media`, saya membangun sistem konfigurasi yang sangat lengkap dan fleksibel:

Sub-fitur pertama adalah Pilihan Tata Letak Layar. Admin dapat memilih mode Split-Screen 68 banding 32 yang membagi layar menjadi video utama dan panel samping warta, atau beralih ke Fullscreen Video 100 persen saat ada pemutaran film dokumenter penting.

Sub-fitur kedua adalah Multi-Sumber Media dan Audio Policy. Sistem mampu memutar siaran dari YouTube, Google Drive dengan perulangan otomatis tanpa jeda, siaran langsung streaming HLS m3u8, maupun video MP4 yang diunggah ke server lokal. Fitur mute audio otomatis memastikan pemutaran video langsung berjalan tanpa terblokir oleh kebijakan autoplay peramban.

Sub-fitur ketiga adalah Panel Samping Agenda dan Teks Berjalan. Admin dapat menampilkan hingga belasan agenda pelatihan terkini dengan rotasi otomatis per 12 detik, didukung running text di bagian bawah layar yang menggabungkan pesan dinas dan warta website.

Sub-fitur keempat yang sangat penting secara operasional adalah Smart Heartbeat 30 Detik. Layar TV di lobi secara mandiri memeriksa pembaruan data setiap 30 detik. Jadi ketika staf humas mengubah video atau teks dari ruang kerjanya, tampilan TV di lobi langsung berganti sendiri tanpa perlu teknisi membawa mouse atau merestart komputer TV.

Dan sub-fitur kelima adalah Integrasi Jadwal Shalat Digital Presisi Makassar berbasis hisab astronomi Kementerian Agama. Sistem menampilkan pengingat waktu shalat secara akurat dan membisukan suara video selama 10 menit saat waktu adzan tiba, serta fitur jam kerja hemat daya yang otomatis menonaktifkan video berat di luar jam dinas kantor."

---

# Direktori Layanan Satu Pintu Linktree Kegiatan Diklat

## Transformasi Akses Informasi Pelatihan Terpadu (`/admin/linktrees`)
- **Latar Belakang & Masalah Operasional:**
  - Menghilangkan fragmentasi tautan penting di grup WhatsApp peserta (link registrasi, materi narasumber, absensi digital harian, link video conference, dan evaluasi akhir yang sering tenggelam).
  - Mengeliminasi ketergantungan pada layanan SaaS pihak ketiga berbayar (seperti Linktree Pro/Bitly) dengan membangun solusi mandiri (*100% self-hosted*) pada domain resmi instansi `sidaengpumakassar.com/link-kegiatan/{slug}`.
- **Tabel Manajemen & Direktori Pelatihan Terpusat:**
  - Pengelolaan direktori kegiatan kedinasan dengan status penayangan (*Semua*, *Terbit*, *Draf*), pencarian nama diklat, dan generator slug otomatis yang ramah dipindai via kode QR pada *standing banner* kelas.
- **Engine Komponen Dinamis & Kustomisasi Identitas Resmi PU:**
  - **Preset Warna Kedinasan:** Navy PU (#1E3A8A), Amber PU (#D97706), Biru Bahari (#0284C7), serta pemilih HEX kustom yang menyelaraskan aksen bingkai, tombol, dan ring logo instansi.
  - **Dynamic Block Builder:** Pengelola bebas menyusun kombinasi **Tombol Tautan** (dilengkapi 11 pilihan ikon aksi seperti Berkas, Form, Kalender, Zoom/Meeting, WhatsApp), **Pembatas Kategori (*Divider*)** untuk memisahkan bab materi, serta **Kotak Maklumat (*Notice Block*)** untuk petunjuk teknis panitia.
- **Penjadwalan Bersyarat Cerdas (*Smart Conditional Badges*):**
  - Tautan absensi atau evaluasi dapat dijadwalkan tanggal dan jam aktifnya. Sebelum jadwal dibuka, tombol secara otomatis memunculkan lencana **"Segera Tersedia"** dan terkunci, mencegah kecurangan presensi tanpa perlu panitia begadang mengedit halaman manual.
- **Live Smartphone Preview & Saluran Bantuan Panitia (*Helpdesk*):**
  - Simulasi layar ponsel di sisi kanan formulir admin yang langsung merender perubahan secara seketika (*real-time WYSIWYG*).
  - Integrasi blok narahubung panitia (*Informasi & Helpdesk PIC*) di bagian bawah halaman untuk menjembatani kendala teknis peserta ke WhatsApp dan email resmi.

## Dokumentasi Tampilan & Output Sub-Fitur Faktual
![Tabel Manajemen Direktori Linktree Kegiatan](screenshots/05-admin-linktree-list.png)
*(Sub-Fitur 1: Panel kendali kurasi direktori `/admin/linktrees` dengan status terbit/draf, slug URL otomatis, dan tanggal pelaksanaan diklat)*

![Panel Builder Dinamis dan Live Phone Preview](screenshots/05-admin-linktree-create-builder.png)
*(Sub-Fitur 2 & 3: Antarmuka pembangun tautan `/admin/linktrees/create` dengan selektor palet warna PU, penambahan blok dinamis, pengatur urutan tombol, dan simulasi pratinjau ponsel cerdas)*

![Output Halaman Tunggal Pelatihan Pemeriksaan Kerusakan Bangunan Gedung](screenshots/05-public-linktree-single-pelatihan.png)
*(Sub-Fitur 4 & 5: Output nyata halaman mandiri peserta di `/link-kegiatan/pelatihan-pemeriksaan-kerusakan-bangunan-gedung` yang diakses via ponsel: identitas Balai, lencana jadwal 20–28 Oktober 2026, tombol aktif vs lencana "Segera Tersedia", serta kontak helpdesk PIC panitia)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, fitur spesifik ketiga yang saya rancang dan bangun secara penuh adalah modul Direktori Tautan Kegiatan Terpadu atau Linktree Kedinasan.

Dalam penyelenggaraan pelatihan teknis di Balai, kita sering mengamati masalah klasik di lapangan: peserta pelatihan sering kali kebingungan mencari tautan penting karena tautan registrasi, modul materi, link Zoom, presensi harian, dan kuesioner evaluasi tersebar terpisah-pisah di percakapan grup WhatsApp. Akibatnya, panitia harus melayani pertanyaan berulang setiap hari. Di sisi lain, instansi pemerintah tidak semestinya bergantung pada layanan komersial pihak ketiga seperti Linktree berbayar.

Untuk menyelesaikan persoalan ini secara tuntas dan mandiri, saya membangun fitur Linktree internal yang terintegrasi langsung di sistem SiDAENG:

Sub-fitur pertama adalah Manajemen Direktori Pelatihan di panel admin. Setiap kegiatan diklat memiliki slug alamat web singkat dan resmi, yang sangat praktis dicetak menjadi kode QR pada standing banner pintu masuk kelas maupun disematkan di bio media sosial Balai.

Sub-fitur kedua adalah Dynamic Component Builder dengan Kustomisasi Identitas PU. Pengelola tidak hanya bisa menambahkan tombol link biasa, tetapi juga dapat menyusun blok pembatas antar-kategori materi, menambahkan kotak catatan maklumat panitia, memilih dari sebelas ragam ikon penjelas, serta memilih palet warna khas Kementerian Pekerjaan Umum—seperti Navy PU dan Amber PU—yang otomatis diaplikasikan pada tombol dan ring logo instansi.

Sub-fitur ketiga yang sangat strategis adalah Penjadwalan Bersyarat Cerdas atau Smart Auto-Schedule. Panitia dapat mengatur tanggal dan jam tayang presensi maupun evaluasi. Seperti yang dapat Bapak/Ibu lihat pada bukti tangkapan layar output nyata di sebelah kanan—yaitu pada Pelatihan Pemeriksaan Kerusakan Bangunan Gedung periode 20 hingga 28 Oktober 2026—tautan yang belum dibuka secara otomatis diberi lencana 'Segera Tersedia' dan terkunci dari akses peserta. Hal ini menjaga integritas kedisiplinan absensi tanpa membebani panitia untuk mengedit link secara manual di luar jam kerja.

Dan yang terakhir, di bagian bawah halaman terdapat kotak Informasi dan Narahubung terintegrasi ke WhatsApp dan email PIC panitia. Halaman ini sangat ringan, responsif, dan hemat kuota internet ketika dibuka di peramban ponsel peserta. Inilah wujud nyata digitalisasi layanan pelatihan yang mandiri, rapi, dan profesional di Balai kita.

Demikian capaian utama pengembangan modul-modul fungsional portal SiDAENG pada periode ini. Selanjutnya, perkenankan saya melaporkan pelaksanaan penugasan khusus dan kontribusi strategis dalam penguatan infrastruktur server serta dukungan ekosistem digital kedinasan Balai."

---

# Penugasan Khusus: Infrastruktur Server & Dukungan Ekosistem Digital Balai

## Penguatan Komputasi Cloud VPS & Peladen On-Premise, Pengawalan Sistem PINISI, dan Fasilitasi Operasional Kedinasan

Sebagai wujud kontribusi komprehensif terhadap ekosistem digital kedinasan di samping pengembangan modul utama web SiDAENG, saya turut diperbantukan dalam penugasan khusus strategis untuk memperkuat keandalan infrastruktur komputasi, menjamin integritas data sistem informasi, serta memfasilitasi agenda operasional di lingkungan Balai Pengembangan Kompetensi PU Wilayah VIII Makassar:

### 1. Penguatan Infrastruktur Server (Cloud VPS & Peladen On-Premise Balai)
* **Pengadaan & Alokasi Cloud VPS Mandiri:** Menyiapkan 2 (dua) unit Cloud VPS terpisah melalui Domainesia dengan konfigurasi perangkat keras identik dan akses jarak jauh terenkripsi (Termius):
  * **Proyek PINISI:** 2 Core vCPU, 2 GB High-Speed RAM, 30 GB SSD Storage (Ubuntu Server LTS, aaPanel LEMP Stack).
  * **Proyek SiArsip:** 2 Core vCPU, 2 GB High-Speed RAM, 30 GB SSD Storage (Ubuntu Server LTS, aaPanel LEMP Stack).
* **Justifikasi Teknis Pemisahan Server (Isolasi Beban dari SiDAENG):**
  * **Keterbatasan Kapasitas Server SiDAENG Eksisting:** Server SiDAENG saat ini dialokasikan khusus untuk menangani beban operasional web portal utama, *streaming signage* video resolusi tinggi, dan tautan kegiatan. Alokasi sumber daya perangkat keras server SiDAENG saat ini **belum mencukupi dan belum memenuhi standar beban agregat** untuk menampung multi-aplikasi monolitik kedinasan secara bersamaan.
  * **Mitigasi *Resource Contention* & *Out-Of-Memory (OOM)*:** Proyek PINISI melayani transaksi data pelatihan intensif, sedangkan SiArsip mengelola repositori berkas digital kearsipan. Menggabungkan kedua sistem ke server yang sama dengan SiDAENG berisiko tinggi memicu perebutan memori/CPU, lonjakan latensi (*latency spikes*), hingga potensi *crash* sistem akibat *Linux OOM Killer*.
  * **Pencegahan *Single Point of Failure (SPOF)*:** Dengan strategi isolasi beban (*workload isolation*), kegagalan atau lonjakan beban pada salah satu aplikasi tidak akan mengganggu ketersediaan layanan pada portal utama SiDAENG maupun layanan publik lainnya.
* **Deployment Aplikasi Web Pajokka di Server SiDAENG:** Melakukan konfigurasi *virtual host* web server, alokasi *environment* PHP 8.4, manajemen sertifikat SSL, dan proses *deployment* sistem aplikasi **PAJOKKA** (`https://pajokka.sidaengpumakassar.com/`) langsung pada peladen server SiDAENG untuk mendukung layanan digitalisasi Balai.
* **Instalasi aaPanel PC Server Cadangan On-Premise:** Melakukan instalasi control panel **aaPanel** pada unit PC Server cadangan kedua di ruang server kantor Balai sebagai persiapan migrasi sistem ke lingkungan Linux Ubuntu guna mendukung pencadangan data lokal dan lingkungan *staging* internal (07 Oktober 2026).

### 2. Pengawalan Teknis & Integritas Data Sistem Informasi Balai
* **Sistem Informasi Pelatihan PINISI:**
  * **Pendampingan On-Site Penyelenggara & Quality Assurance (QA) Lapangan:** Turun langsung mendatangi seksi penyelenggara pelatihan untuk mendampingi pengoperasian sistem PINISI, menyelesaikan kendala teknis secara langsung di tempat (*troubleshooting on-site*), mengamati penerapan sistem secara nyata di lapangan, serta mencatat evaluasi fitur yang belum selaras dengan alur kerja riil sebagai bagian dari fungsi *Quality Assurance* (QA) dan penyempurnaan sistem berkelanjutan.
  * **Tim IT & Operator Demonstrator Soft Launching:** Bertindak sebagai tim teknis dan operator demonstrator alur sistem pada agenda rapat *Soft Launching* Website PINISI, memaparkan alur navigasi fitur kepada pimpinan dan seluruh peserta rapat (25 September 2026).

### 3. Dukungan Sarana Prasarana & Pelaksanaan *Live Event* Kedinasan (KLOP PU)
* **Sub-Operator & Navigator Visual Talkshow Kedinasan:** Bertugas mendampingi operator utama sebagai navigator visual pada kegiatan *Talkshow SPAM Regional Mamminasata Mengalir* melalui platform streaming resmi KLOP PU, memantau keselarasan alur visual, pergantian tata letak layar, dan ketepatan penayangan materi presentasi sesuai *rundown* siaran (06 Oktober 2026).
* **Penyiapan Sarana Prasarana Teknis (Sarpras) Studio KLOP:** Melakukan penataan instalasi perangkat keras audio-visual, pencahayaan, dan perkabelan untuk mendukung kelancaran produksi rekaman program *podcast* serta *live talkshow* edukasi ke-PU-an di Balai (30 September & 02 Oktober 2026).

---

## Matriks Rekapitulasi Penugasan Khusus & Kontribusi Strategis Balai

| Bidang Fokus | Lingkup / Sistem Terkait | Uraian Aktivitas & Konfigurasi Teknis | Output & Dampak Nyata bagi Balai |
| :--- | :--- | :--- | :--- |
| **Infrastruktur Cloud** | **Cloud VPS Proyek PINISI & SiArsip** | Pengadaan 2 unit VPS (2 Core vCPU, 2GB RAM, 30GB SSD), OS Linux Ubuntu Server LTS, instalasi aaPanel via Termius | Lingkungan komputasi mandiri dan terisolasi dari beban server web SiDAENG |
| **Deployment Subdomain** | **Aplikasi PAJOKKA (`pajokka.sidaengpumakassar.com`)** | Konfigurasi virtual host server SiDAENG, environment PHP 8.4, SSL Cloudflare, dan deployment aplikasi | Layanan aplikasi PAJOKKA aktif dan dapat diakses publik dengan stabil |
| **Infrastruktur On-Premise** | **PC Server Cadangan Ruang Server** | Instalasi control panel aaPanel pada unit PC Server cadangan kedua di ruang server Balai | Kesiapan peladen pencadangan data (*backup*) & lingkungan *staging* internal Linux |
| **Sistem Informasi Diklat** | **Sistem PINISI Bapekom VIII** | Pendampingan on-site seksi penyelenggara, troubleshooting langsung, observasi lapangan, evaluasi QA, & demo soft launching | Pendampingan teknis intensif, mitigasi kendala operasional, & peningkatan kualitas sistem (QA) |
| **Operasional Event** | **Platform Streaming KLOP PU** | Sub-operator / navigator visual materi Talkshow SPAM Mamminasata & penyiapan sarpras podcast | Kelancaran siaran langsung kedinasan & diseminasi program infrastruktur air minum |

---

## Bukti Dokumentasi & Pelaksanaan Penugasan Lapangan

![Kontrol Panel aaPanel Cloud VPS PINISI dan SiArsip](screenshots/06-aapanel-cloud-vps.png)
*(Slot Dokumentasi 1: Tangkapan layar antarmuka kontrol panel aaPanel pada Cloud VPS Ubuntu: alokasi 2 Core CPU, 2GB RAM, 30GB SSD, konfigurasi LEMP stack, dan pemantauan beban sistem)*

![Kontrol Panel aaPanel Server Cadangan Ruang Server Balai](screenshots/06-aapanel-server-cadangan-lokal.png)
*(Slot Dokumentasi 2: Tangkapan layar antarmuka kontrol panel aaPanel pada unit PC Server cadangan Linux di ruang server Balai Bapekom PU Wilayah VIII Makassar)*

![Dokumentasi Fisik Penataan & Pengkabelan Server di Ruang Server Balai](screenshots/06-ruang-server-dan-jaringan-fisik.png)
*(Slot Dokumentasi 3: Foto dokumentasi fisik perangkat PC server cadangan di ruang server Balai, instalasi OS Linux dan aaPanel bersama tim IT, serta dukungan teknis operasional Balai)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, sebagai penutup pemaparan laporan kemajuan magang periode kedua ini, perkenankan saya menyampaikan penugasan khusus dan kontribusi strategis yang saya laksanakan untuk mendukung kelancaran ekosistem teknologi informasi dan operasional di Balai Pengembangan Kompetensi PU Wilayah VIII Makassar.

Penugasan ini mencakup tiga bidang fokus utama: pertama penguatan infrastruktur komputasi server, kedua pendampingan teknis sistem informasi kedinasan, dan ketiga dukungan operasional sarana siaran kedinasan.

Bidang fokus pertama adalah infrastruktur server. Untuk menjamin keandalan sistem PINISI dan SiArsip, saya menyiapkan dua unit Cloud VPS mandiri dengan spesifikasi masing-masing 2 Core vCPU, RAM 2 Gigabyte, dan penyimpanan 30 Gigabyte SSD berbasis Linux Ubuntu Server dan control panel aaPanel. 
Mengapa kedua sistem ini tidak digabung ke dalam server portal SiDAENG? Pertimbangan utamanya adalah kapasitas dan keandalan. Server SiDAENG saat ini difokuskan untuk menangani trafik web portal utama, tayangan streaming TV digital signage, dan tautan kegiatan. Kapasitas perangkat kerasnya belum memadai untuk menampung multi-aplikasi monolitik sekaligus. Jika dipaksakan bergabung, risiko perebutan sumber daya memori dan crash akibat kehabisan memori (Out-Of-Memory) sangat besar. Dengan isolasi beban kerja pada Cloud VPS mandiri, kita mengeliminasi Single Point of Failure sehingga stabilitas seluruh sistem terjamin.
Selain penyiapan Cloud VPS, pada server SiDAENG saya juga melakukan konfigurasi virtual host dan mendeploy aplikasi web PAJOKKA pada subdomain resmi pajokka.sidaengpumakassar.com dengan lingkungan PHP 8.4 dan proteksi SSL. Di ranah peladen on-premise kantor Balai, saya juga menginstalasi kontrol panel aaPanel pada PC server cadangan di ruang server untuk memfasilitasi pencadangan data lokal dan lingkungan staging internal.

Bidang fokus kedua adalah pengawalan teknis sistem informasi Balai. Pada sistem PINISI, peran saya tidak hanya di balik meja; saya sering terjun langsung mendatangi rekan-rekan seksi penyelenggara pelatihan untuk mendampingi penggunaan sistem secara langsung dan menyelesaikan kendala teknis saat itu juga (troubleshooting on-site). Saya mengamati bagaimana sistem ini diterapkan secara nyata di lapangan oleh penyelenggara, lalu mencatat seluruh evaluasi apabila ditemukan alur atau fitur yang belum sesuai dengan kebutuhan kerja lapangan, yang kami dokumentasikan sebagai fungsi Quality Assurance (QA) demi penyempurnaan sistem yang berkelanjutan. Selain itu, saya juga dipercaya bertindak sebagai tim IT dan operator demonstrator alur fitur pada rapat soft launching website PINISI.

Bidang fokus ketiga adalah dukungan sarana prasarana dan siaran langsung kedinasan. Saya bertugas sebagai sub-operator dan navigator visual materi presentasi pada siaran Talkshow SPAM Regional Mamminasata Mengalir melalui platform KLOP PU, serta membantu penyiapan sarana audio-visual untuk produksi rekaman podcast edukasi kedinasan di Balai.

Seluruh rekapitulasi penugasan ini telah terangkum secara sistematis pada tabel matriks di hadapan Bapak/Ibu sekalian, didukung dokumentasi konfigurasi sistem dan kegiatan lapangan.

Demikian seluruh rangkaian laporan kemajuan magang periode kedua, baik pengembangan fitur modul utama CMS SiDAENG maupun penugasan khusus penguatan infrastruktur dan sistem kedinasan Balai. Terima kasih yang sebesar-besarnya atas perhatian, arahan, dan dukungan Bapak, Ibu, dan teman-teman sekalian. Waktu selanjutnya saya kembalikan kepada forum untuk sesi diskusi dan tanya jawab."
