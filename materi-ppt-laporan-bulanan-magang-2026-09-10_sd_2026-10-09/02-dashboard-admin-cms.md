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