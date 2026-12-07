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