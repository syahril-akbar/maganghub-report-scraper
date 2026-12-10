# Migrasi PINISI: Arsitektur & Alur Cutover (VPS → Server Balai)

## Spesifikasi Sumber vs Target Migrasi (21 November 2026)
- **Domain Publik:** `https://pinisi.sidaengpumakassar.com` (di balik **Cloudflare Flexible SSL**)
- **Sumber (VPS Lama):** DomaiNesia aaPanel (`103.191.63.182` / `sarnaenib84`), path `/www/wwwroot/pinisi8-bapekom8`, **MySQL `8.0.45`**
- **Target (Server Kantor):** Windows Server — **Laravel Herd** (`192.168.30.200` / Publik `27.123.222.217`), path `C:\Users\PC-30\Herd\pinisi8-bapekom8`, **PHP `8.4.27`**, **MariaDB `12.3.2`**, **Node `v24.19.0`**

```mermaid
flowchart LR
    A["VPS DomaiNesia aaPanel\n103.191.63.182 | MySQL 8.0.45"] -->|"1. php artisan down\n2. Dump & Normalisasi Collation"| B["Transfer Database & 334 Berkas Storage"]
    B -->|"3. Import MariaDB 12.3.2\n4. Junction & Nginx Herd"| C["Server Kantor (Laravel Herd)\n192.168.30.200 | PHP 8.4.27"]
    D["Pengguna Publik"] -->|"HTTPS"| E["Cloudflare Flexible SSL\npinisi.sidaengpumakassar.com"]
    E -->|"Cutover A Record -> 27.123.222.217"| C
    A -.->|"Standby Rollback < 5 Menit\n(php artisan up + revert DNS)"| E
```

## Konfigurasi Produksi & Otomasi Server Kantor
| Komponen | Implementasi Teknis di Server Balai |
|---|---|
| **Routing & Junction Herd** | `C:\Users\PC-30\Herd\pinisi.sidaengpumakassar.com` → `C:\Users\PC-30\Herd\pinisi8-bapekom8` |
| **Nginx & HTTPS Proxy** | `pinisi.sidaengpumakassar.com.conf` (`listen 0.0.0.0:80/443 ssl`, `fastcgi_param HTTPS on`, `client_max_body_size 128M`) |
| **Database & Collation** | MariaDB `12.3.2` (`127.0.0.1:3306`, DB `pinisi_qjtp5r`), normalisasi `utf8mb4_0900_ai_ci` → `utf8mb4_unicode_ci` |
| **Storage Link** | Directory junction `public\storage` → `storage\app\public` (`334` berkas utuh) |
| **Task Scheduler** | Windows Task Scheduler `PinisiScheduleRun` berjalan setiap `1` menit (`php artisan schedule:run`) |
| **WhatsApp Gateway** | Node `v24.19.0` (`whatsapp-service/server.js`) di `127.0.0.1:3001` via `Pinisi_WA.vbs` (Startup Windows) |
| **Proteksi Downtime** | `"autoUpdate": false` di `config.json` Herd + `Herd_Startup.vbs` otomatis saat server reboot |

## Mitigasi Risiko & Pengujian Pasca-Cutover
- **Verifikasi Endpoint Publik:** `GET /` → `302` ke `/dashboard`, `GET /login` → `200 OK` (aset `https://` bersih tanpa *mixed-content*), dan berkas PDF delta `/storage/bukti/4581/...pdf` → `200 OK`.
- **WhatsApp Gateway:** `http://127.0.0.1:3001/health` → `{"ok":true}`, `/status` → `200 OK` (`waiting_qr`).
- **Standby Rollback (< 5 Menit):** VPS lama tetap dipertahankan dalam status `php artisan down --retry=60` selama 24–72 jam sebagai jaring pengaman instan.

## Dokumentasi Teknis Migrasi
![Konfigurasi Laravel Herd & Status Layanan PINISI](screenshots/02-migrasi-pinisi-herd-server-balai.jpg)
*Gambar 2.1: Pengecekan langsung konsol Laravel Herd dan performa Server Kantor (PC-30) saat migrasi layanan produksi balai.*

---

**Catatan presenter:**
"Slide ini menjelaskan bagaimana proses migrasi sistem PINISI dari VPS DomaiNesia ke Server Kantor balai dilakukan secara terstruktur tanpa kehilangan data.

Secara arsitektur, kita memindahkan beban aplikasi dari lingkungan Linux aaPanel dengan MySQL 8.0.45 ke Server Kantor Windows menggunakan Laravel Herd dengan PHP 8.4.27 dan MariaDB 12.3.2. Tantangan utamanya adalah perbedaan engine database—sehingga saat dump final diambil setelah VPS masuk mode maintenance, kami melakukan normalisasi collation dari utf8mb4_0900_ai_ci ke utf8mb4_unicode_ci agar seluruh skema dan indeks terbaca mulus di MariaDB.

Selain aplikasi web dan Nginx, seluruh layanan pendukung juga ikut dipindahkan: Task Scheduler untuk cron job per menit, WhatsApp Gateway berbasis Node.js di port 3001 lewat skrip startup otomatis, serta menonaktifkan auto-update Laravel Herd agar tidak memicu restart mendadak di jam kerja.

Untuk menjaga keamanan cutover, VPS lama tidak langsung dimatikan, melainkan disiagakan dalam mode maintenance selama 24 hingga 72 jam. Jika terjadi kendala darurat, rollback dapat dilakukan di bawah 5 menit cukup dengan mengembalikan A record Cloudflare ke IP VPS lama."
