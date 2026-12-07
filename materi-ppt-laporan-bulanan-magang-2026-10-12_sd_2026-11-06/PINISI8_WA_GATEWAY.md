# Materi Fitur WhatsApp Gateway — PINISI 8

**Aplikasi:** PINISI 8 — Balai Pengembangan Kompetensi PU Wilayah VIII Makassar
**URL modul:** `https://pinisi.sidaengpumakassar.com/sistem/wa-gateway`
**Hak akses:** role `sistem` saja
**Sumber:** kode produksi di `/www/wwwroot/pinisi8-bapekom8` (branch `main`, commit `60951b2`)
**Disusun:** 9 November 2026

---

## Daftar Isi

1. [Ringkasan](#1-ringkasan)
2. [Arsitektur](#2-arsitektur)
3. [Komponen dan Lokasi File](#3-komponen-dan-lokasi-file)
4. [Struktur Database](#4-struktur-database)
5. [Konfigurasi Environment](#5-konfigurasi-environment)
6. [Hak Akses (RBAC)](#6-hak-akses-rbac)
7. [Panduan Antarmuka per Tab](#7-panduan-antarmuka-per-tab)
8. [Alur Pengiriman Pesan (Dispatcher)](#8-alur-pengiriman-pesan-dispatcher)
9. [Katalog Trigger dan Template](#9-katalog-trigger-dan-template)
10. [Variabel Dinamis Template](#10-variabel-dinamis-template)
11. [Penjadwalan Otomatis (Cron)](#11-penjadwalan-otomatis-cron)
12. [Integrasi dengan Modul Lain](#12-integrasi-dengan-modul-lain)
13. [Referensi Endpoint](#13-referensi-endpoint)
14. [Microservice Node.js (Baileys)](#14-microservice-nodejs-baileys)
15. [SOP Operasional](#15-sop-operasional)
16. [Troubleshooting](#16-troubleshooting)
17. [Keamanan](#17-keamanan)
18. [Pengujian Otomatis](#18-pengujian-otomatis)
19. [Kondisi Produksi Saat Ini](#19-kondisi-produksi-saat-ini-per-9-november-2026)
20. [Catatan Teknis dan Rekomendasi Perbaikan](#20-catatan-teknis-dan-rekomendasi-perbaikan)
21. [Glosarium](#21-glosarium)

---

## 1. Ringkasan

WhatsApp Gateway adalah modul PINISI 8 untuk mengirim **notifikasi otomatis ke grup WhatsApp**. Ada dua jenis sasaran:

| Sasaran | Isi pesan | Sumber JID grup |
|---|---|---|
| **Penyelenggara** (grup internal panitia/pimpinan) | Peringatan status, eskalasi, disposisi, bukti dukung, tenggat checklist, milestone H-15/H-7/H-3/H-1, penugasan pengajar | `wa_settings.admin_group_jid` |
| **Peserta** (grup per kelas pelatihan) | Info pembukaan kelas, pengingat evaluasi KLOP | `pelatihans.wa_group_jid` |

Batasan desain:

- **Hanya kirim (outbound).** Bot tidak membaca atau membalas pesan masuk.
- **Hanya ke grup.** JID harus berakhiran `@g.us`. Nomor pribadi ditolak.
- **Satu akun bot.** Satu nomor WhatsApp ditautkan lewat QR (Linked Devices).
- **Tanpa antrean (queue).** Pesan dikirim langsung saat event terjadi (sinkron).

---

## 2. Arsitektur

```
┌────────────────────────── VPS (sarnaenib84) ──────────────────────────┐
│                                                                        │
│  Browser admin ──HTTPS──▶ Nginx ──▶ Laravel (PHP)                      │
│                                     │                                  │
│   Event aplikasi                    │  WaGatewayController (UI/admin)  │
│   (checklist, bukti, eskalasi,      │  NotificationService (hook)      │
│    pengajar, cron harian)  ────────▶│  WhatsAppDispatcher (aturan)     │
│                                     │  BaileysClient (HTTP client)     │
│                                     │  ProcessManager (start/stop)     │
│                                     ▼                                  │
│                       HTTP 127.0.0.1:3001 + header X-Service-Secret    │
│                                     │                                  │
│                                     ▼                                  │
│                    whatsapp-service/server.js (Node.js 22)             │
│                    Express + @whiskeysockets/baileys                   │
│                    Sesi: whatsapp-service/session/                     │
│                                     │                                  │
└─────────────────────────────────────┼──────────────────────────────────┘
                                      ▼ WebSocket (Multi-Device)
                              Server WhatsApp ──▶ Grup WA
```

Pembagian tanggung jawab:

| Lapisan | Tanggung jawab |
|---|---|
| **Laravel** | Aturan bisnis: kapan kirim, ke grup mana, template apa, dedup, jam hening, audit log |
| **Node.js (Baileys)** | Hanya transport: menjaga koneksi WhatsApp, membuat QR, kirim teks ke grup, join grup lewat link |
| **MySQL/MariaDB** | Pengaturan, template, riwayat kirim (`wa_logs`), pemetaan grup per pelatihan |

Microservice dibuat **stateless** terhadap aturan bisnis. Semua keputusan ada di Laravel, jadi template dan aturan bisa diubah tanpa restart Node.

---

## 3. Komponen dan Lokasi File

| File | Fungsi |
|---|---|
| `routes/web.php` (baris 184–199) | 15 route `/sistem/wa-gateway/*`, middleware `can:sistem` |
| `routes/web.php` (baris 111–112) | `admin.kelola.wa-sync`, `admin.kelola.wa-broadcast` (modul Kelola) |
| `app/Http/Controllers/WaGatewayController.php` | Controller halaman dan aksi admin |
| `app/Services/WhatsApp/WhatsAppDispatcher.php` | Inti aturan pengiriman: master switch, jam hening, dedup, render template, simpan log |
| `app/Services/WhatsApp/BaileysClient.php` | HTTP client ke microservice (timeout 4 dtk, connect 2 dtk) |
| `app/Services/WhatsApp/ProcessManager.php` | Start/stop/restart proses Node, health check, baca log, `npm install/update`, cek dependensi |
| `app/Services/NotificationService.php` | Hook `dispatchWhatsAppGroupAlert()` dari event aplikasi |
| `app/Console/Commands/NotifikasiOtomatis.php` | Command `notifikasi:otomatis` (milestone dan tenggat) |
| `routes/console.php` | Jadwal: `notifikasi:otomatis` 08:00, pembersihan `wa_logs` > 30 hari 03:00 |
| `app/Models/WaSetting.php`, `WaTemplate.php`, `WaLog.php` | Model Eloquent |
| `database/migrations/2026_10_18_060000_create_wa_gateway_tables.php` | Skema tabel |
| `database/seeders/WaGatewaySeeder.php` | Pengaturan default + template resmi |
| `resources/views/pages/wa-gateway.blade.php` | UI 7 tab (±1.950 baris) |
| `whatsapp-service/server.js` | Microservice Express + Baileys |
| `whatsapp-service/session/` | Kredensial sesi WhatsApp (**rahasia**) |
| `storage/app/wa-service.pid` | PID proses Node |
| `storage/logs/wa-service.log` | Log stdout/stderr Node (format JSON pino) |
| `tests/Feature/WaGatewayFeatureTest.php` | 15 test fitur |
| `docs/PRD_WHATSAPP_BOT.md`, `docs/RBAC_WHATSAPP_GATEWAY.md`, `docs/TODO_WHATSAPP_BOT.md` | Dokumen desain awal |

---

## 4. Struktur Database

### 4.1 `wa_settings` (satu baris, diambil lewat `WaSetting::current()`)

| Kolom | Tipe | Default | Keterangan |
|---|---|---|---|
| `service_url` | string | `http://127.0.0.1:3001` | Disimpan, **tidak dipakai**. URL aktual dari `config/services.php` |
| `api_key` | string null | `WA_SERVICE_SECRET` | Disimpan, **tidak dipakai**. Secret aktual dari `.env` |
| `admin_group_jid` | string(100) null | — | JID grup penyelenggara (`1203…@g.us`) |
| `admin_group_name` | string(255) null | — | Label grup penyelenggara |
| `is_enabled` | bool | `true` | **Master switch.** Jika `false`, semua dispatch otomatis dilewati |
| `send_hour` | string(10) | `08:00` | Tampil di UI; **tidak memengaruhi jadwal** (lihat §20) |
| `reminder_milestones` | json | `[15,7,3,1]` | Disimpan; command memakai konstanta sendiri |
| `cooldown_min` | smallint | `2` | Dipakai sebagai basis debounce (min. 10 dtk) |
| `cooldown_max` | smallint | `5` | Divalidasi, **tidak dipakai** di logika kirim |
| `quiet_hours_enabled` | bool | `false` | Aktifkan jam hening |
| `quiet_hours_start` / `_end` | string(10) | `21:00` / `07:00` | Rentang jam hening (WITA), mendukung lintas tengah malam |

### 4.2 `wa_templates`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `code` | string(50) unique | Kode trigger, contoh `REMINDER_TENGGAT` |
| `category` | enum `penyelenggara` / `peserta` | **Menentukan grup tujuan** |
| `name` | string(150) | Nama tampilan |
| `template_body` | text | Isi pesan dengan placeholder `{variabel}` dan format WA (`*tebal*`) |
| `is_active` | bool | Jika `false`, trigger dilewati tanpa log |

### 4.3 `wa_logs` (outbox / riwayat kirim)

| Kolom | Tipe | Keterangan |
|---|---|---|
| `pelatihan_id` | FK null, `nullOnDelete` | Pelatihan terkait |
| `target_type` | enum `penyelenggara` / `peserta` | Sasaran |
| `group_jid`, `group_name` | string | Tujuan (`UNKNOWN` jika grup belum disetel) |
| `trigger_code` | string(50) | Kode trigger, atau `DIRECT_TEST_MESSAGE` untuk uji coba |
| `message` | text | Pesan final setelah render |
| `status` | enum `success` / `failed` / `pending` | `pending` tidak dipakai (tanpa antrean) |
| `response_payload` | json | Respons gateway (`message_id` atau `error`) |
| `sent_at` | timestamp null | Diisi hanya jika sukses |
| `retry_count` | smallint | Bertambah setiap Kirim Ulang |

Index: `(target_type, status)`, `trigger_code`, `created_at`.

### 4.4 Tambahan kolom di `pelatihans`

| Kolom | Keterangan |
|---|---|
| `wa_group_jid` | JID grup peserta |
| `wa_group_name` | Nama grup |
| `wa_invite_link` | Link undangan yang dipakai saat join |

---

## 5. Konfigurasi Environment

`.env` Laravel:

```dotenv
WHATSAPP_SERVICE_URL=http://127.0.0.1:3001
WHATSAPP_SERVICE_PORT=3001
WA_SERVICE_SECRET=<string acak panjang>
```

Dipetakan di `config/services.php`:

```php
'whatsapp' => [
    'url'    => env('WHATSAPP_SERVICE_URL', 'http://127.0.0.1:3001'),
    'port'   => env('WHATSAPP_SERVICE_PORT', 3001),
    'secret' => env('WA_SERVICE_SECRET', ''),
],
```

Saat tombol **Start** ditekan, `ProcessManager` meneruskan `PORT`, `WA_SERVICE_SECRET`, dan `NODE_ENV=production` sebagai environment proses Node. Setelah mengubah `.env`, jalankan `php artisan config:cache`, lalu **Restart** service.

Variabel opsional Node: `LOG_LEVEL` (default `info`).

---

## 6. Hak Akses (RBAC)

Pertahanan berlapis:

1. **Route:** grup `/sistem/*` memakai `middleware('can:sistem')`.
2. **Gate:** `Gate::define('sistem', fn($u) => $u->hasRole('sistem'))`.
3. **UI:** menu sidebar "WA Gateway" hanya dirender untuk role `sistem` (`AppServiceProvider`).
4. **Audit:** aksi penting dicatat ke `log_aktivitas`.

| Aksi | sistem | admin | pic | pimpinan |
|---|:---:|:---:|:---:|:---:|
| Buka `/sistem/wa-gateway` | ✔ | 403 | 403 | 403 |
| Start/Stop/Restart, npm install/update | ✔ | — | — | — |
| Scan QR, logout sesi | ✔ | — | — | — |
| Ubah pengaturan dan template | ✔ | — | — | — |
| Lihat log, kirim ulang, uji kirim | ✔ | — | — | — |
| Hubungkan grup kelas (`/admin/kelola` → wa-sync) | ✔ | ✔ | ✔ | — |
| Broadcast ke peserta (`wa-broadcast`) | ✔ | ✔ | ✔ | — |
| Menerima notifikasi di grup | — | — | — | penerima |

Aksi yang tercatat di `log_aktivitas`:

| `aksi` | Pemicu |
|---|---|
| `wa_service_start/stop/restart/check_deps/install_deps/update_deps` | Tombol tab Engine |
| `wa_socket_logout` | Putus Sesi |
| `update_wa_settings` | Simpan Pengaturan |
| `update_wa_template` | Simpan Template |

> Join grup, test send, resend, dan hapus log **tidak** tercatat di `log_aktivitas`. Jejaknya hanya ada di `wa_logs`, atau tidak ada sama sekali untuk join dan hapus log.

---

## 7. Panduan Antarmuka per Tab

Bagian atas halaman:

- **Hero banner:** badge `DAEMON RUNNING` / `DAEMON STOPPED` dan tombol **Uji Coba Kirim**.
- **Kartu KPI:**
  - *Pesan Terkirim* = jumlah `wa_logs.status = success` (sepanjang masa, setelah pembersihan 30 hari)
  - *Pesan Gagal* = jumlah `status = failed`
  - *Template Aktif* = `is_active = true`, ditampilkan "x / 10" (catatan: di DB ada 11 template)
  - *Grup Kelas Terhubung* = pelatihan dengan `wa_group_jid` / jumlah pelatihan tahun berjalan
- Navigasi: tab di desktop, dropdown di layar kecil. Parameter `?tab=settings` / `?tab=logs` membuka tab tertentu setelah redirect.
- Halaman melakukan polling status berkala (`setInterval`) untuk status daemon dan socket.

### Tab 1 — Kontrol Engine & CLI

| Elemen | Fungsi |
|---|---|
| **Start** | Bebaskan port 3001 (`fuser -k`), jalankan `node server.js` di background, tulis PID, tunggu health check ≤ 3 dtk |
| **Stop** | `kill -15`, lalu `kill -9` jika masih hidup, bebaskan port, hapus file PID |
| **Restart** | Stop → jeda 1,2 dtk → Start |
| **Cek Dependensi** | Menampilkan path dan versi node/npm, keberadaan `package.json`, `node_modules`, Baileys beserta versinya, dan izin tulis direktori |
| **npm install / npm update** | Menjalankan npm di `whatsapp-service/` (timeout 180 dtk, cache di `storage/framework/cache/npm-cache`, HOME di `storage/app/npm-home`) |
| **Live console** | Menampilkan ±150 baris terakhir `storage/logs/wa-service.log`; secret disensor `***REDACTED_SECRET***` |
| **Segarkan / Bersihkan** | Muat ulang log atau kosongkan file log |

Status daemon dihitung dari dua sinyal:

| PID hidup | `/health` OK | Status |
|:---:|:---:|---|
| ✔ | ✔ | `running` |
| ✔ | ✘ | `starting` (booting atau hang) |
| ✘ | ✔ | `running` (dijalankan di luar PID tracking, misal manual/PM2) |
| ✘ | ✘ | `stopped` |

> "Daemon running" **belum berarti** WhatsApp terhubung. Status akun dicek di Tab 2.

### Tab 2 — Sesi QR & Perangkat

Status socket dari endpoint Node `/status`:

| `status` | Arti | Tindakan |
|---|---|---|
| `connected` | Akun bot tertaut, siap kirim | — |
| `waiting_qr` | Belum tertaut, QR tersedia | Scan QR |
| `connecting` | Proses handshake | Tunggu |
| `disconnected` | Terputus; Node mencoba reconnect tiap 4 dtk (kecuali logout) | Tunggu, atau Segarkan Sesi |

Saat terhubung, kartu menampilkan nama akun, nomor, dan platform ("Ubuntu (Baileys Multi-Device)").

- **Segarkan Sesi** (`restart-socket`): tutup socket lalu inisialisasi ulang setelah 1,5 dtk. Sesi tetap tersimpan, tidak perlu scan ulang.
- **Putus Sesi (Logout)** (`logout-socket`): logout dari WhatsApp, **hapus folder `session/`**, lalu muncul QR baru. Perlu scan ulang.

### Tab 3 — Pemetaan Grup WA

1. **Join grup via link undangan.** Tempel `https://chat.whatsapp.com/XXXX`, lalu pilih salah satu:
   - centang *jadikan Grup Penyelenggara* → disimpan ke `wa_settings.admin_group_*`, atau
   - pilih pelatihan → disimpan ke `pelatihans.wa_group_*` dan `wa_invite_link`.
   Bot memanggil `groupGetInviteInfo` lalu `groupAcceptInvite`.
2. **Daftar Grup yang Diikuti Bot:** hasil `groupFetchAllParticipating` (nama, JID, jumlah anggota), urut abjad.
3. **Pemetaan Grup Peserta per Pelatihan (tahun berjalan):** tabel Kode, Nama, Jadwal, Grup, JID, dan Aksi.

> Grup dengan setelan "hanya admin yang boleh kirim pesan" mengharuskan bot dijadikan admin grup. Jika tidak, kirim pesan akan gagal.

### Tab 4 — Template Pesan Dinamis

- Daftar template per kategori. Klik salah satu untuk membuka editor.
- **Chip variabel:** klik untuk menyisipkan `{variabel}` di posisi kursor.
- **Simulasi chat:** pratinjau gelembung WhatsApp (format `*tebal*`).
- Toggle **aktif/nonaktif** dan **Simpan Template** (`PATCH`, validasi: `template_body` wajib, `is_active` boolean).
- `code` dan `category` tidak bisa diubah dari UI.

### Tab 5 — Scheduler & Anti-Spam

| Field | Validasi | Efek nyata |
|---|---|---|
| Aktifkan Gateway (`is_enabled`) | boolean | Master switch untuk semua dispatch otomatis |
| Grup Internal Penyelenggara (nama + JID) | ≤255 / ≤100 karakter | Tujuan semua template kategori penyelenggara |
| Waktu Pengiriman Cron Harian | wajib | **Belum terhubung ke scheduler** (jadwal tetap 08:00) |
| Cooldown min / max (detik) | min 1–60, max ≥ min dan ≤ 120 | `min` menjadi basis debounce (dipaksa ≥ 10 dtk); `max` tidak dipakai |
| Jam Hening (aktif, mulai, selesai) | — | Dispatch otomatis **dibuang** (bukan ditunda) di rentang ini |

### Tab 6 — Outbox & Delivery Log

- Filter **status** (Sukses/Gagal), **sasaran** (Penyelenggara/Peserta), dan **cari** (nama grup, JID, isi pesan, trigger). 20 baris per halaman.
- Kolom: Waktu, Sasaran & Grup, Trigger, Cuplikan Pesan, Status, Aksi.
- **Kirim Ulang:** kirim ulang `message` ke `group_jid` yang sama. `retry_count` +1; jika sukses status menjadi `success` dan `sent_at` diisi.
- **Bersihkan > 30 Hari:** hapus log lebih tua dari 30 hari. Endpoint juga menerima `mode=all` untuk menghapus semua log.

### Tab 7 — Uji Coba Langsung

| Sasaran | Tujuan |
|---|---|
| `penyelenggara` | `admin_group_jid` |
| `pelatihan` | `wa_group_jid` milik pelatihan yang dipilih |
| `custom` | JID manual; jika tanpa `@`, otomatis ditambah `@g.us` |

Pesan maksimal 4.000 karakter. Respons mentah gateway ditampilkan di panel kanan. Setiap uji dicatat di `wa_logs` dengan trigger `DIRECT_TEST_MESSAGE`.

> Uji coba **tidak melewati** master switch, jam hening, maupun dedup. Pesan langsung dikirim.

---

## 8. Alur Pengiriman Pesan (Dispatcher)

`WhatsAppDispatcher::dispatch(string $triggerCode, array $context, ?Pelatihan $pelatihan)`

```
Event ──▶ dispatch()
  1. is_enabled = false?                 ──▶ SKIP (tanpa log)
  2. Dalam jam hening?                   ──▶ SKIP (tanpa log, hanya Log::info)
  3. Dedup / debounce:
     a. MILESTONE_BERKALA, WARNING_STATUS: sudah sukses hari ini untuk
        pelatihan yang sama (+ tag milestone)  ──▶ SKIP
     b. REMINDER_TENGGAT: sudah sukses hari ini dengan nama checklist
        yang sama di isi pesan                 ──▶ SKIP
     c. CHECKLIST_TOGGLED, BUKTI_UPLOADED: ada log trigger yang sama untuk
        pelatihan yang sama dalam max(10, cooldown_min) detik ──▶ SKIP
  4. Template code aktif ada?            ──▶ tidak: SKIP (tanpa log)
  5. Tentukan tujuan dari template.category:
        penyelenggara → wa_settings.admin_group_jid
        peserta       → pelatihan.wa_group_jid
     JID kosong?                         ──▶ FAILED, log group_jid=UNKNOWN
  6. renderMessage(): ganti {variabel}
  7. BaileysClient::sendGroup() ──HTTP──▶ Node /send-group
  8. Simpan wa_logs (success/failed + response_payload)
  Exception apa pun ditangkap: Log::error, return success=false
  (event aplikasi utama tidak ikut gagal)
```

Poin penting:

- **Fail-safe:** kegagalan WhatsApp tidak menggagalkan aksi pengguna (upload bukti, centang checklist, dan lain-lain).
- **Sinkron:** request pengguna menunggu respons gateway sampai 4 dtk. Jika Node mati, aksi terasa lambat sebesar itu.
- **Hanya yang benar-benar dikirim yang tercatat.** Pesan yang di-skip (gateway off, jam hening, dedup, template nonaktif) tidak muncul di Outbox.

---

## 9. Katalog Trigger dan Template

Semua template kategori **penyelenggara** dikirim ke grup internal. Kategori **peserta** dikirim ke grup kelas.

| # | Kode | Kategori | Pemicu | Sumber |
|---|---|---|---|---|
| 1 | `WARNING_STATUS` | penyelenggara | Status pelatihan berubah menjadi **merah/kuning** | `NotificationService::notifyWarning` |
| 2 | `ARAHAN_KEPALA_BALAI` | penyelenggara | Kepala Balai memberi keputusan eskalasi, diteruskan ke Kasi Penyelenggaraan | `notifyKeputusan` (aktor role `kepala_balai`) |
| 3 | `KEPUTUSAN_ESKALASI` | penyelenggara | Kasi Penyelenggaraan memberi instruksi tindak lanjut ke PIC | `notifyKeputusan` |
| 4 | `BUKTI_UPLOADED` | penyelenggara | Bukti dukung diunggah atau diubah | `notifyBuktiUploaded` |
| 5 | `CHECKLIST_TOGGLED` | penyelenggara | Tahapan checklist ditandai selesai/belum | `notifyChecklistToggled` |
| 6 | `PIC_DISPOSISI` | penyelenggara | PIC ditugaskan ke tahapan | `notifyPicDisposisi` |
| 7 | `REMINDER_TENGGAT` | penyelenggara | Cron: tenggat checklist **hari ini (H-0)**, atau **overdue** pada checklist kritis | `notifyChecklistTenggat` |
| 8 | `MILESTONE_BERKALA` | penyelenggara | Cron: H-15/H-7/H-3/H-1 sebelum `tgl_mulai` (pelatihan tidak hijau) | `notifyMilestone` |
| 9 | `PENGAJAR_ASSIGNED` | penyelenggara | Pengajar/widyaiswara ditugaskan ke pelatihan | `PengajarController` |
| 10 | `PESERTA_PEMBUKAAN` | peserta | Tombol broadcast di `/admin/kelola` | `KelolaController::broadcastPeserta` |
| 11 | `PESERTA_EVALUASI_KLOP` | peserta | Tombol broadcast di `/admin/kelola` | `KelolaController::broadcastPeserta` |

Catatan pemicu tenggat:

- Command juga menghitung H-2 dan H-1, tetapi WhatsApp hanya terkirim untuk **H-0** dan **overdue kritis**. H-2/H-1 hanya menjadi notifikasi in-app.
- Jika `trigger_code` tidak dikirim ke `dispatchWhatsAppGroupAlert()`, kode ditebak dari isi context: `keputusan` → `KEPUTUSAN_ESKALASI`, `milestone` → `MILESTONE_BERKALA`, dan seterusnya. Fallback terakhir: `CHECKLIST_TOGGLED`.

Contoh template (`REMINDER_TENGGAT`):

```text
⏰ *PENGINGAT JATUH TEMPO CHECKLIST*
Balai Pengembangan Kompetensi PU Wilayah VIII Makassar

Pelatihan: *{nama_pelatihan}*
Tahapan: *{nama_tahapan}*
Batas Waktu: *{tenggat}* ({h_sisa})
PIC Penanggung Jawab: {pic_nama}

Mohon panitia memastikan tahapan terselesaikan dan berkas bukti dukung telah diunggah ke sistem.

🔗 Tautan Checklist: {link_checklist}
```

Mengembalikan template ke default: `php artisan db:seed --class=WaGatewaySeeder --force`.
Seeder memakai `updateOrCreate` berdasarkan `code`, jadi **semua isi template hasil edit akan tertimpa**.

---

## 10. Variabel Dinamis Template

Placeholder yang tidak dikenali dibiarkan apa adanya. Nilai kosong umumnya menjadi `-`.

**Pelatihan**

| Variabel | Sumber |
|---|---|
| `{nama_pelatihan}` | `pelatihan.nama` |
| `{kode_pelatihan}` | `pelatihan.kode` |
| `{status_pelatihan}` / `{status_sop}` | context `status_pelatihan`/`status_sop`, atau `pelatihan.status` (huruf besar) |
| `{jadwal}` | `pelatihan.jadwal` |
| `{metode}` | `pelatihan.metode` (default `Klasikal`) |
| `{bidang}` | `pelatihan.bidang` |
| `{tahun}` | tahun `tgl_mulai` |

**Tahapan / checklist**

| Variabel | Sumber |
|---|---|
| `{nama_tahapan}` | `checklist.nama` |
| `{fase}` | `checklist.fase` |
| `{tenggat}` | `checklist.tenggat`, format `d F Y` |
| `{h_sisa}` | context, misal `Hari Ini`, `Lewat Tenggat` |
| `{status_tahapan}` | context, atau `Selesai` / `Belum Selesai` |

**Eskalasi, bukti, dan disposisi**

| Variabel | Sumber |
|---|---|
| `{keputusan}`, `{alasan_eskalasi}` | context eskalasi |
| `{actor_nama}` | pelaku aksi (default `Sistem`) |
| `{aksi_bukti}`, `{catatan_bukti}` | context upload bukti |
| `{pic_nama}` | berjenjang: context → `checklist.pic_label` → `checklist.pic.name` → `pelatihan.pic_label` → `pelatihan.pic.name` → `-` |
| `{disposisi_note}` | keterangan disposisi |
| `{milestone}` | `H-15` / `H-7` / `H-3` / `H-1` |
| `{pending_count}` | jumlah tahapan belum selesai |

**Pengajar**

| Variabel | Sumber |
|---|---|
| `{nama_pengajar}`, `{instansi_pengajar}` | model Pengajar |
| `{mata_pelatihan}`, `{jp}`, `{tgl_mengajar}` | input penugasan |

**Tautan dan umum**

| Variabel | Nilai |
|---|---|
| `{link_checklist}` | `{APP_URL}/admin/checklist?pelatihan_id=…&focus=…` |
| `{link_kendali}` | `{APP_URL}/pimpinan/kendali` |
| `{link_pengajar}` | `{APP_URL}/admin/pengajar/{id}` |
| `{link_klop}` | `https://klop.pu.go.id` |
| `{nama_instansi}` | `Balai Pengembangan Kompetensi PU Wilayah VIII Makassar` |
| `{waktu_sekarang}` | waktu WITA, misal `09 Nov 2026, 08:00 WITA` |

> Chip di editor UI baru memuat sebagian variabel. Variabel lain di tabel ini tetap berfungsi jika diketik manual.

---

## 11. Penjadwalan Otomatis (Cron)

Crontab server:

```cron
* * * * * cd /www/wwwroot/pinisi8-bapekom8 && php artisan schedule:run >> /dev/null 2>&1
```

`routes/console.php`:

| Jadwal | Tugas |
|---|---|
| 02:00 | `app:backup` |
| **08:00** | `notifikasi:otomatis` (milestone dan tenggat; memicu WA) |
| 03:00 | Hapus `wa_logs` lebih tua dari 30 hari |

Uji manual:

```bash
php artisan notifikasi:otomatis              # jalankan normal
php artisan notifikasi:otomatis --days=7     # hanya milestone H-7
php artisan notifikasi:otomatis --force      # abaikan dedup notifikasi in-app
```

> `--force` hanya melewati dedup notifikasi in-app. Dedup WhatsApp di Dispatcher tetap berlaku.

---

## 12. Integrasi dengan Modul Lain

### Modul Kelola (`/admin/kelola`) — role admin, pic, sistem

- **Hubungkan Bot** (`POST /admin/kelola/{pelatihan}/wa-sync`): bot join lewat `wa_invite_link`, lalu `wa_group_jid` dan `wa_group_name` tersimpan.
- **Broadcast** (`POST /admin/kelola/{pelatihan}/wa-broadcast`, `trigger` = `PESERTA_PEMBUKAAN` | `PESERTA_EVALUASI_KLOP`): lewat Dispatcher, jadi master switch dan jam hening tetap berlaku.

### Modul lain (otomatis)

Checklist (toggle), Bukti Dukung (upload), Eskalasi/Kendali (keputusan pimpinan), Disposisi PIC, Status pelatihan, dan Pengajar memanggil `NotificationService` atau Dispatcher secara langsung.

---

## 13. Referensi Endpoint

### Laravel (prefix `/sistem/wa-gateway`, auth + `can:sistem`, CSRF untuk POST/PATCH)

| Method | Path | Nama route | Fungsi | Respons |
|---|---|---|---|---|
| GET | `/` | `sistem.wa-gateway` | Halaman (query: `status`, `target`, `cari`, `tab`) | HTML |
| POST | `/service-action` | `.service-action` | `action` = start, stop, restart, check_deps, install_deps/npm_install, update_deps/npm_update | JSON |
| GET | `/service-status` | `.service-status` | Status daemon | JSON |
| GET | `/logs?lines=N` | `.logs` | Tail log Node (default 120) | JSON |
| POST | `/clear-logs` | `.clear-logs` | Kosongkan file log | JSON |
| GET | `/socket-status` | `.socket-status` | Status WA + QR (data URL) | JSON |
| POST | `/restart-socket` | `.restart-socket` | Restart socket | JSON |
| POST | `/logout-socket` | `.logout-socket` | Logout + hapus sesi | JSON |
| POST | `/settings` | `.settings` | Simpan pengaturan | Redirect `?tab=settings` |
| PATCH | `/templates/{template}` | `.templates.update` | `template_body`, `is_active` | JSON |
| GET | `/groups` | `.groups` | Daftar grup bot | JSON |
| POST | `/join-group` | `.join-group` | `invite_url`, `set_as_admin?`, `pelatihan_id?` | JSON |
| POST | `/test-send` | `.test-send` | `target_type`, `pelatihan_id?`, `custom_jid?`, `message` | JSON |
| POST | `/resend/{log}` | `.resend` | Kirim ulang log | JSON |
| POST | `/clear-old-logs` | `.clear-old-logs` | `mode` = older_30_days (default) atau `all` | Redirect `?tab=logs` |

### Microservice Node (`127.0.0.1:3001`, header `X-Service-Secret` wajib kecuali `/health`)

| Method | Path | Body | Respons sukses | Error |
|---|---|---|---|---|
| GET | `/health` | — | `{ok, uptime}` | — |
| GET | `/status` | — | `{status, qr, qr_image, qr_timestamp, bot_user, uptime_seconds, memory_mb}` | 401 |
| POST | `/send-group` | `{group_jid, message}` | `{success, message_id, timestamp}` | 400 (parameter/bukan `@g.us`), 503 (belum terhubung), 500 |
| GET | `/groups` | — | `{success, count, groups[]}` | 503, 500 |
| POST | `/join-link` | `{invite_url}` atau `{code}` | `{success, group_jid, group_name, size}` | 400 (link tidak valid), 503, 500 |
| POST | `/restart` | — | `{success, message}` | 500 |
| POST | `/logout` | — | `{success, message}` | 500 |

Contoh uji dari shell VPS:

```bash
cd /www/wwwroot/pinisi8-bapekom8
S=$(grep ^WA_SERVICE_SECRET .env | cut -d= -f2-)
curl -s 127.0.0.1:3001/health
curl -s -H "X-Service-Secret: $S" 127.0.0.1:3001/status | python3 -m json.tool | head -20
curl -s -H "X-Service-Secret: $S" -H 'Content-Type: application/json' \
  -d '{"group_jid":"1203xxxxxxxxxx@g.us","message":"tes"}' 127.0.0.1:3001/send-group
```

---

## 14. Microservice Node.js (Baileys)

- **Stack:** Node 22, Express 4, `@whiskeysockets/baileys` ^6.7.9, `pino`, `qrcode`, `cors`. ES Module (`"type": "module"`).
- **Binding:** hanya `127.0.0.1` (tidak terbuka ke internet).
- **Sesi:** `useMultiFileAuthState('session/')`, permission `0700`. Folder ini setara dengan "kunci login" akun WA.
- **Profil socket:** `Browsers.ubuntu('Chrome')`, `syncFullHistory: false`, `markOnlineOnConnect: false`, keepalive 25 dtk, timeout 60 dtk.
- **Abaikan pesan masuk:** `shouldIgnoreJid: () => true`. Error dekripsi `Bad MAC` / `Failed to decrypt` disaring dari log.
- **Reconnect:** saat koneksi tertutup karena sebab selain `loggedOut`, reconnect otomatis setelah 4 dtk. Jika `loggedOut` (perangkat dihapus dari HP), folder sesi dikosongkan dan QR baru dibuat.
- **PID:** ditulis ke `storage/app/wa-service.pid` saat start, dihapus saat SIGINT/SIGTERM.
- **Batas body:** 2 MB.

---

## 15. SOP Operasional

### 15.1 Instalasi pertama / server baru

```bash
cd /www/wwwroot/pinisi8-bapekom8
php artisan migrate --force
php artisan db:seed --class=WaGatewaySeeder --force
# set WHATSAPP_SERVICE_URL, WHATSAPP_SERVICE_PORT, WA_SERVICE_SECRET di .env
php artisan config:cache
chown -R www:www whatsapp-service
```

Lalu di UI:

1. Tab 1: **Cek Dependensi**. Jika `node_modules` belum ada, klik **npm install**.
2. Tab 1: **Start**, lalu pastikan badge `DAEMON RUNNING`.
3. Tab 2: scan QR dari HP bot (WhatsApp → Perangkat Tertaut → Tautkan Perangkat).
4. Tab 3: join grup penyelenggara via link dan centang *Grup Penyelenggara*.
5. Tab 5: pastikan **Aktifkan Gateway** dicentang, lalu simpan.
6. Tab 7: uji kirim ke penyelenggara dan pastikan pesan masuk di grup.

### 15.2 Menautkan ulang akun bot (status `waiting_qr`)

1. Tab 2, tunggu QR muncul (refresh otomatis).
2. Scan dari HP nomor bot.
3. Status menjadi `connected`, lalu lakukan uji kirim di Tab 7.
4. Tab 6: filter Gagal, lalu **Kirim Ulang** pesan penting yang tertunda.

### 15.3 Menghubungkan grup kelas baru

- Opsi A (PIC/admin): `/admin/kelola` → isi link grup → **Hubungkan Bot**.
- Opsi B (sistem): Tab 3 → tempel link → pilih pelatihan → Join.
- Jika grup membatasi pengiriman hanya untuk admin, jadikan nomor bot admin grup.

### 15.4 Mengganti nomor bot

1. Tab 2 → **Putus Sesi (Logout)**.
2. Scan QR dengan nomor baru.
3. Nomor baru **belum menjadi anggota grup apa pun**. Join ulang grup penyelenggara dan semua grup kelas (Tab 3 / Kelola).
4. Uji kirim.

### 15.5 Menonaktifkan sementara

- Semua notifikasi otomatis: Tab 5, hilangkan centang **Aktifkan Gateway**.
- Satu jenis notifikasi: Tab 4, nonaktifkan template terkait.
- Malam hari: aktifkan **Jam Hening**.

### 15.6 Setelah update kode atau reboot server

- Proses Node **tidak otomatis jalan setelah reboot** (tidak ada systemd/PM2). Buka Tab 1 lalu **Start**.
- Setelah `git pull` yang mengubah `server.js` atau `package.json`: **npm install** (jika perlu), lalu **Restart**.

---

## 16. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| Log gagal: *"Socket WhatsApp belum terhubung. Silakan scan QR terlebih dahulu."* | Akun bot logout/terputus; status `waiting_qr` | Scan ulang QR (§15.2), lalu Kirim Ulang |
| *"cURL error 7 / Connection refused"* | Proses Node mati | Tab 1 → Start |
| *"cURL error 28: Operation timed out after 4000 ms"* | Node hang/lambat, atau WA lambat merespons | Restart socket; jika berulang, Restart service |
| *"Target grup WhatsApp untuk penyelenggara belum ditentukan"*, JID `UNKNOWN` | `admin_group_jid` kosong | Tab 3/5: set grup penyelenggara |
| Broadcast peserta: *"Pelatihan ini belum memiliki WhatsApp Group JID"* | Grup kelas belum di-sync | Hubungkan Bot di Kelola |
| *"Target JID harus berupa WhatsApp Group (berakhiran @g.us)"* | JID nomor pribadi atau salah format | Pakai JID grup dari Tab 3 |
| *"Tautan undangan WhatsApp tidak valid"* | Format link salah | Gunakan `https://chat.whatsapp.com/<kode>` |
| Join gagal (*kedaluwarsa / dikeluarkan*) | Link di-reset admin grup, atau bot pernah di-kick | Minta link baru |
| Notifikasi tidak muncul dan tidak ada di Outbox | Di-skip: gateway off, jam hening, dedup, template nonaktif | Cek Tab 5 dan Tab 4; lihat `storage/logs/laravel.log` (`WhatsApp message deferred`) |
| `401 Unauthorized: invalid service secret` | `WA_SERVICE_SECRET` di `.env` berbeda dengan yang dipakai proses Node | `php artisan config:cache`, lalu Restart service |
| npm install: `EACCES` / exit 243 | Izin folder | `chown -R www:www whatsapp-service` |
| Status `starting` terus | Port 3001 dipakai proses lain / Node crash saat boot | Lihat console Tab 1; Stop lalu Start (port dibebaskan otomatis) |
| Aksi pengguna (upload/centang) terasa lambat ±4 dtk | Node mati, Laravel menunggu timeout | Nyalakan service atau matikan master switch |

Perintah diagnosa di VPS:

```bash
cd /www/wwwroot/pinisi8-bapekom8
cat storage/app/wa-service.pid; ps aux | grep '[n]ode server.js'
ss -ltnp | grep 3001
curl -s 127.0.0.1:3001/health
tail -50 storage/logs/wa-service.log
grep -i whatsapp storage/logs/laravel.log | tail -20
php artisan tinker --execute='echo App\Models\WaLog::latest()->take(5)->get(["trigger_code","status","created_at"]);'
```

---

## 17. Keamanan

Kontrol yang sudah ada:

- Microservice hanya listen di `127.0.0.1`, jadi tidak bisa diakses dari luar server.
- Header `X-Service-Secret` untuk semua endpoint kecuali `/health`.
- Secret disensor saat log ditampilkan di UI.
- Route admin dibatasi `can:sistem`. Perintah npm di-whitelist (`install`/`update`).
- Hanya JID grup (`@g.us`) yang diterima. Bot tidak memproses pesan masuk, sehingga tidak ada permukaan serangan dari chat.
- Folder sesi permission `0700`.

Hal yang perlu dijaga:

- **Folder `whatsapp-service/session/` = akses penuh akun WhatsApp bot.** Jangan dicommit, jangan dibagikan, dan jangan ikut backup publik.
- **`WA_SERVICE_SECRET` wajib diisi.** Jika kosong, `authGuard` meloloskan semua request ke microservice.
- Akun role `sistem` bisa mengirim teks bebas ke grup mana pun yang diikuti bot (Uji Coba custom JID). Batasi jumlah akun `sistem`.
- Gunakan nomor khusus bot, bukan nomor pribadi pegawai. Baileys adalah klien tidak resmi, jadi selalu ada risiko nomor diblokir WhatsApp jika dipakai untuk spam.

---

## 18. Pengujian Otomatis

File: `tests/Feature/WaGatewayFeatureTest.php` (15 test).

| Test | Yang diuji |
|---|---|
| `test_guest_cannot_access_wa_gateway` | Tamu diarahkan ke login |
| `test_non_sistem_user_cannot_access_wa_gateway` | Non-sistem mendapat 403 |
| `test_sistem_user_can_view_wa_gateway_dashboard` | Halaman tampil |
| `test_service_status_endpoint`, `test_socket_status_endpoint` | Endpoint status |
| `test_update_settings_and_audit_log_keterangan` | Simpan pengaturan + audit |
| `test_update_template_and_audit_log_keterangan` | Simpan template + audit |
| `test_test_send_with_custom_jid_and_logging` | Uji kirim + log |
| `test_resend_log_increments_retry_count` | Kirim ulang |
| `test_clear_old_logs` | Pembersihan log |
| `test_whatsapp_dispatcher_renders_status_tahapan_correctly` | Render variabel |
| `test_notification_service_dispatches_correct_trigger_codes` | Pemetaan trigger |
| `test_broadcast_peserta_requires_group_jid`, `..._sends_messages_and_records_logs` | Broadcast peserta |
| `test_dispatcher_dedup_prevents_duplicate_daily_send` | Dedup harian |

Menjalankan test di VPS. Wajib `config:clear` dulu agar test tidak memakai DB produksi:

```bash
php artisan config:clear
php artisan test --filter=WaGatewayFeatureTest
php artisan config:cache && php artisan route:cache && php artisan view:cache
```

---

## 19. Kondisi Produksi Saat Ini (per 9 November 2026)

| Item | Nilai |
|---|---|
| Proses Node | **Hidup** sejak 18 Okt 2026 (PID 1963826), `/health` OK, RAM ±250 MB |
| Status socket WA | **`waiting_qr` — bot TIDAK tertaut** |
| Folder `session/` | Kosong (terakhir berubah 30 Okt 2026 21:45, indikasi logout) |
| Pesan sukses terakhir | 29 Okt 2026 08:00 |
| Pesan gagal terakhir | 8 Nov 2026 08:00 |
| Total log | 177 (90 sukses, 87 gagal) |
| Penyebab gagal | 86× "Socket WhatsApp belum terhubung", 1× timeout 4 dtk |
| Template | 11 (semua dari seeder) |
| Grup penyelenggara | Sudah disetel |
| Grup kelas terhubung | **0 pelatihan** |
| Pengaturan | Gateway aktif, `send_hour` 07:30 (tidak berefek; cron tetap 08:00), jam hening nonaktif, cooldown 2–5 |
| Log Node `wa-service.log` | Tidak bertambah sejak 18 Okt (kemungkinan file dikosongkan saat proses berjalan; console UI tidak lagi mencerminkan kondisi terbaru) |

**Tindakan segera:** scan ulang QR di Tab 2 (§15.2), lalu kirim ulang pesan gagal yang masih relevan.

---

## 20. Catatan Teknis dan Rekomendasi Perbaikan

Hasil telaah kode. Urutan berdasarkan dampak.

| # | Temuan | Dampak | Saran |
|---|---|---|---|
| 1 | **Tidak ada alert saat bot logout.** Bot terputus sejak ±30 Okt tanpa ada yang tahu | Semua notifikasi gagal ±10 hari | Cek `/status` di scheduler; jika bukan `connected`, kirim notifikasi in-app/email ke role `sistem` |
| 2 | **Node tidak auto-start setelah reboot/crash** (tanpa systemd/PM2) | Gateway mati diam-diam | Buat unit systemd `pinisi-wa.service` (`Restart=always`, `User=www`, `EnvironmentFile`) |
| 3 | **`send_hour` tidak terhubung** ke scheduler (hard-coded `dailyAt('08:00')`) | Admin mengira jadwal berubah | `Schedule::command(...)->dailyAt(WaSetting::current()->send_hour)`, atau hapus field dari UI |
| 4 | **Jam hening membuang pesan**, tidak menunda, dan tidak tercatat | Pesan event malam hilang permanen | Simpan sebagai `status=pending`, kirim saat jam hening berakhir |
| 5 | **Dedup `REMINDER_TENGGAT` berdasarkan nama checklist** (`LIKE %nama%`) lintas pelatihan | Checklist bernama sama di pelatihan lain bisa ter-skip | Dedup berdasarkan `checklist_id` (tambah kolom di `wa_logs`) |
| 6 | **Debounce `CHECKLIST_TOGGLED`/`BUKTI_UPLOADED` per pelatihan**, bukan per checklist | Aksi pada tahapan berbeda dalam 10 dtk tidak terkirim | Kunci debounce per `checklist_id` |
| 7 | `cooldown_max`, `service_url`, `api_key`, `reminder_milestones` disimpan tetapi tidak dipakai | Pengaturan menyesatkan | Pakai atau hapus dari UI/skema |
| 8 | Pengiriman **sinkron** di request pengguna | Aksi lambat sampai 4 dtk jika Node bermasalah | Pindahkan ke queue job (`ShouldQueue`) dengan retry |
| 9 | KPI "Template Aktif x / **10**" hard-coded, padahal ada 11 template | Tampilan salah | Ganti dengan `WaTemplate::count()` |
| 10 | Join grup, test send, resend, dan hapus log tidak masuk `log_aktivitas` | Jejak audit kurang | Tambah `LogAktivitas::create` |
| 11 | `clear-old-logs mode=all` tanpa konfirmasi di server | Riwayat bisa terhapus total | Tambah konfirmasi / batasi |
| 12 | Chip variabel di editor hanya sebagian | Admin tidak tahu variabel lain | Tampilkan daftar lengkap seperti §10 |
| 13 | `authGuard` lolos jika `WA_SERVICE_SECRET` kosong | Proses lokal lain bisa memakai bot | Tolak start jika secret kosong |

---

## 21. Glosarium

| Istilah | Arti |
|---|---|
| **Baileys** | Library Node.js tidak resmi yang meniru WhatsApp Web (Multi-Device) |
| **JID** | Jabber ID, alamat WhatsApp. Grup: `1203…@g.us`; pribadi: `62…@s.whatsapp.net` |
| **Linked Devices** | Fitur WhatsApp untuk menautkan perangkat lain lewat scan QR |
| **Sesi** | Kredensial tersimpan di `session/`, agar tidak perlu scan ulang |
| **Trigger code** | Kode event yang memilih template, misal `BUKTI_UPLOADED` |
| **Dispatcher** | Kelas Laravel yang memutuskan kirim/tidak dan merender pesan |
| **Dedup** | Pencegahan pesan sama terkirim berulang dalam satu hari |
| **Debounce / cooldown** | Jeda minimum antar pesan dari aksi cepat berulang |
| **Quiet hours / Jam Hening** | Rentang waktu tanpa pengiriman otomatis |
| **Outbox** | Riwayat pesan di tabel `wa_logs` |
| **Milestone H-n** | Pengingat n hari sebelum pelatihan dimulai |
| **KLOP** | Portal evaluasi pembelajaran Kementerian PU (`klop.pu.go.id`) |
