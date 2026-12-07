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
