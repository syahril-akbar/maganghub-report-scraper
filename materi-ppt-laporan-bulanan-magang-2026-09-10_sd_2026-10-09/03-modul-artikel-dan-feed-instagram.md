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