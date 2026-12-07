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