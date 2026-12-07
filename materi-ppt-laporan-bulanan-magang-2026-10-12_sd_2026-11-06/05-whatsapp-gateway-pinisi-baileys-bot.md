# Otomasi Notifikasi WhatsApp Gateway PINISI 8 (Self-Hosted Baileys Bot)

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
