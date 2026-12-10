# Laporan Lengkap Hasil Migrasi PINISI

- **Tanggal:** 21 November 2026
- **Domain:** `https://pinisi.sidaengpumakassar.com`
- **Sumber:** VPS DomaiNesia aaPanel (`103.191.63.182` / `sarnaenib84`, `/www/wwwroot/pinisi8-bapekom8`)
- **Target:** Server Kantor Windows — Laravel Herd (`192.168.30.200` / Publik `27.123.222.217`, `C:\Users\PC-30\Herd\pinisi8-bapekom8`)
- **Status:** Live & Terverifikasi

## 1. Ringkasan Eksekutif

- **Aplikasi:** Berjalan normal di balik Cloudflare Flexible SSL (`/` → `302` ke `/dashboard`, `/login` → `200`).
- **Database:** `35` dari `35` tabel dan seluruh data inti cocok `100%` (MySQL `8.0.45` → MariaDB `12.3.2`).
- **Storage:** `334` dari `334` berkas di `storage/app/public` tertransfer utuh dan dapat diakses via `/storage/...`.
- **Pengujian:** `php artisan test` lulus (`274 passed, 1 skipped`, `1.469 assertions`).
- **VPS Lama:** Tetap dalam mode `php artisan down --retry=60` sebagai standby rollback.

## 2. Perubahan Pra-Migrasi di Repositori

- **Commit:** `e67ffe6` — `fix(rekap): dukung hapus bukti dukung isu tersimpan dan sinkronisasi ke monitoring`
- **Berkas:** `app/Http/Controllers/RekapDataController.php`, `resources/views/pages/rekap-data.blade.php`
- **Remote:** `https://github.com/syahril-akbar/pinisi8-bapekom8.git` (`main`)

## 3. Arsitektur & Konfigurasi Server Kantor

| Komponen | Detail Implementasi |
|---|---|
| **Direktori Aplikasi** | `C:\Users\PC-30\Herd\pinisi8-bapekom8` |
| **Junction Domain Herd** | `C:\Users\PC-30\Herd\pinisi.sidaengpumakassar.com` → `C:\Users\PC-30\Herd\pinisi8-bapekom8` |
| **PHP Runtime** | PHP `8.4.27` (Herd, OPcache & seluruh ekstensi wajib aktif) |
| **Database** | MariaDB `12.3.2` (`127.0.0.1:3306`, DB `pinisi_qjtp5r`, collation `utf8mb4_unicode_ci`) |
| **Konfigurasi `.env`** | `APP_NAME="PINISI"`, `APP_ENV=production`, `APP_DEBUG=false`, `APP_URL=https://pinisi.sidaengpumakassar.com`, `APP_KEY` & `WA_SERVICE_SECRET` identik dengan VPS, `BACKUP_MYSQLDUMP="C:/Program Files/MariaDB 12.3/bin/mysqldump.exe"` |
| **Nginx Herd** | `C:\Users\PC-30\.config\herd\config\valet\Nginx\pinisi.sidaengpumakassar.com.conf` (`listen 0.0.0.0:80` & `443 ssl`, `fastcgi_param HTTPS on;`, `HTTP_X_FORWARDED_PROTO https;`, `client_max_body_size 128M;`) |
| **Sertifikat SSL** | Self-signed `pinisi.sidaengpumakassar.com.crt` & `.key` di `C:\Users\PC-30\.config\herd\config\valet\Certificates\` |
| **Storage Link** | Junction `public\storage` → `storage\app\public` |
| **Scheduler** | Task Scheduler `PinisiScheduleRun` (tiap `1` menit: `artisan schedule:run`) |
| **WhatsApp Gateway** | Node `v24.19.0` (`whatsapp-service/server.js`) berjalan detached di `127.0.0.1:3001` via `Pinisi_WA.vbs` di folder Startup Windows |

## 4. Verifikasi Database (`MySQL 8.0.45` → `MariaDB 12.3.2`)

Dump final diambil setelah VPS masuk mode maintenance (`php artisan down`), dengan normalisasi collation `utf8mb4_0900_ai_ci` → `utf8mb4_unicode_ci`.

| Tabel | Baris (VPS) | Baris (Server Kantor) | Status |
|---|---:|---:|---|
| `app_settings` | 12 | 12 | Cocok |
| `buktis` | 477 | 477 | Cocok |
| `checklists` | 1.281 | 1.281 | Cocok |
| `log_aktivitas` | 255 | 255 | Cocok |
| `migrations` | 46 | 46 | Cocok |
| `model_has_roles` | 27 | 27 | Cocok |
| `monitoring_isus` | 1 | 1 | Cocok |
| `monitoring_peserta` | 2.087 | 2.087 | Cocok |
| `monitoring_recaps` | 34 | 34 | Cocok |
| `notifications` | 8.415 | 8.415 | Cocok |
| `pelatihan_pengajar` | 18 | 18 | Cocok |
| `pelatihan_user` | 105 | 105 | Cocok |
| `pelatihans` | 34 | 34 | Cocok |
| `pengajars` | 32 | 32 | Cocok |
| `pustaka_sops` | 14 | 14 | Cocok |
| `rekap_klops` | 65 | 65 | Cocok |
| `roles` | 6 | 6 | Cocok |
| `template_sops` | 181 | 181 | Cocok |
| `users` | 17 | 17 | Cocok |
| `wa_logs` | 292 | 292 | Cocok |
| `wa_settings` | 1 | 1 | Cocok |
| `wa_templates` | 11 | 11 | Cocok |
| `sessions` / `cache` | 67 / 0 | 76 / 1 | Bertambah (trafik live aktif) |
| 11 tabel sistem/kosong lainnya (`exports`, `failed_import_rows`, `failed_jobs`, `imports`, `job_batches`, `jobs`, `cache_locks`, `model_has_permissions`, `password_reset_tokens`, `permissions`, `role_has_permissions`) | 0 | 0 | Cocok |

## 5. Verifikasi Storage & Pengujian Pasca-Cutover

- **Storage (`storage/app/public`):** `334` berkas di VPS = `334` berkas di server kantor (`avatars`, `bukti`, `bukti_isu`, `pustaka`, `tanda_tangan`), termasuk berkas delta `bukti/4581/ZmeWZhkwmRCUd44RJyw6uvTkg048uWmuKJiRF9ic.pdf`.
- **Publik via Cloudflare:**
  - `GET https://pinisi.sidaengpumakassar.com/` → `302` ke `/dashboard`
  - `GET https://pinisi.sidaengpumakassar.com/login` → `200 OK` (aset `https://`, tanpa mixed-content)
  - `GET https://pinisi.sidaengpumakassar.com/storage/bukti/4581/ZmeWZhkwmRCUd44RJyw6uvTkg048uWmuKJiRF9ic.pdf` → `200 OK`
- **WhatsApp Gateway:** `http://127.0.0.1:3001/health` → `{"ok":true}`, `/status` → `200 OK` (`waiting_qr`, siap scan QR di menu WA Gateway).

## 6. Mitigasi Risiko & Standby Rollback

- **Standby Rollback (< 5 menit):** VPS `103.191.63.182` tetap dalam mode `php artisan down` selama 24–72 jam. Jika terjadi kendala darurat, kembalikan A record Cloudflare ke `103.191.63.182` dan jalankan `php artisan up` di VPS.
- **Pencegahan Downtime Herd:** `"autoUpdate": false` aktif di `C:\Users\PC-30\.config\herd\config\config.json`, serta `Herd_Startup.vbs` dan `Pinisi_WA.vbs` terdaftar di Startup Windows.
