# Integrasi Data SiDAENG ↔ PINISI & Optimasi Layanan Publik

## Integrasi Lintas Sistem (`PINISI ↔ SiDAENG`)
- **Sinkronisasi Data Pelatihan Publik (01 Des):** Menghubungkan data pelatihan dari PINISI ke halaman depan SiDAENG dengan penyaringan ketat agar hanya informasi publik yang ditampilkan.
- **Sinkronisasi Jenjang Pendidikan SD/SMP & Ekspor Excel (03 Des):** Pembaruan skema data dan sinkronisasi jenjang pendidikan antara Web PINISI dan SiDAENG hingga fitur ekspor rekapitulasi Excel.

## Pemeliharaan & Optimasi Layanan Publik SiDAENG
- **Buku Tamu Publik & Terminal POS Security (11 Nov):** Memperbaiki validasi berlapis unggahan foto dan dokumen PDF pada antarmuka dinamis, menambah opsi kamera/unggah pada input manual POS, serta menyediakan akses cetak stand QR.
- **Metadata Berbagi Artikel Berita (16 Nov):** Menyelaraskan judul, deskripsi, kata kunci, URL kanonis, dan gambar sampul (*Open Graph*) pada halaman detail berita beserta pengujian otomatis agar pratinjau tautan tampil akurat saat dibagikan.
- **Bapekom TV Smart Display (03 Des):** Merapikan dan mengoptimalkan tata letak antarmuka siaran lobi untuk resolusi layar Smart TV.

## Stabilisasi Pra-Migrasi PINISI (11 Nov)
- **Impor Peserta & Parser XML Rich Text XLSX:** Memperlebar kolom tabel monitoring peserta, menyatukan logika impor, dan memperbaiki parser XML sel teks kaya Excel agar impor massal bebas gagal.
- **Integritas Data Produksi:** Membersihkan data bukti dummy produksi serta menyesuaikan logika reset status otomatis *checklist* penyelenggaraan saat bukti dukung terakhir dihapus (dengan penekanan *event observer* agar tidak memicu notifikasi massal).

## Dokumentasi Layanan Publik SiDAENG & PINISI
![Monitoring per Pelatihan PINISI Pasca-Sinkronisasi](screenshots/06-pinisi-live-monitoring-pendidikan.jpg)
*Gambar 6.1: Tampilan live `pinisi.sidaengpumakassar.com/pimpinan/monitoring` pasca-pembaruan kolom tingkat pendidikan dan sinkronisasi data ke SiDAENG.*

---

**Catatan presenter:**
"Pilar teknis ketiga adalah integrasi data antara PINISI dan SiDAENG serta pemeliharaan layanan publik yang sudah berjalan.

Pada SiDAENG, kami menghubungkan data pelatihan dari PINISI ke halaman depan publik dengan penyaringan data sensitif, menyelaraskan jenjang pendidikan hingga ekspor Excel, memperbaiki metadata berbagi tautan berita, menyempurnakan fitur unggah foto dan PDF pada Terminal POS Security, serta merapikan tampilan Bapekom TV agar proporsional di layar Smart TV lobi.

Sementara pada PINISI sebelum proses migrasi dijalankan, kami juga memperbaiki parser XML rich text XLSX untuk impor peserta, membersihkan data bukti dummy produksi, dan merapikan aturan reset status otomatis checklist agar seluruh data bersih sebelum dipindahkan ke Server Balai."
