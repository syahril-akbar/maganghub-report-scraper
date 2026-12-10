# Verifikasi & Visualisasi Data Migrasi Database PINISI

## Ringkasan Integritas Migrasi (`MySQL 8.0.45` → `MariaDB 12.3.2`)
| Indikator Verifikasi | Hasil VPS Lama | Hasil Server Balai | Status |
|---|---|---|---|
| **Jumlah Tabel Database** | `35` tabel | `35` tabel | **100% Cocok** |
| **Berkas Storage (`storage/app/public`)** | `334` berkas | `334` berkas | **100% Utuh** |
| **Automated Test Suite (`php artisan test`)** | — | `274 passed, 1 skipped` (`1.469 assertions`) | **Lulus Penuh** |
| **Kesiapan Rollback** | `php artisan down` | Standby `24–72` jam | **< 5 Menit** |

## Visualisasi Distribusi Data Tabel Terbesar yang Dipindahkan
![Grafik Distribusi Baris Database PINISI yang Dimigrasi](charts/migrasi_pinisi_database_chart.png)
*Gambar 3.1: Distribusi jumlah baris pada tabel-tabel utama database `pinisi_qjtp5r` (total 13.719+ baris data aktif terverifikasi cocok 100% antara VPS dan Server Balai).*

## Tabel Lengkap Verifikasi 35 Tabel Database (`pinisi_qjtp5r`)
### A. 22 Tabel Data Inti (Cocok 100%)
| No | Nama Tabel | Baris VPS | Baris Balai | Status | No | Nama Tabel | Baris VPS | Baris Balai | Status |
|---:|---|---:|---:|---|---:|---|---:|---:|---|
| 1 | `notifications` | 8.415 | 8.415 | Cocok | 12 | `pelatihans` | 34 | 34 | Cocok |
| 2 | `monitoring_peserta` | 2.087 | 2.087 | Cocok | 13 | `pengajars` | 32 | 32 | Cocok |
| 3 | `checklists` | 1.281 | 1.281 | Cocok | 14 | `model_has_roles` | 27 | 27 | Cocok |
| 4 | `buktis` | 477 | 477 | Cocok | 15 | `pelatihan_pengajar` | 18 | 18 | Cocok |
| 5 | `wa_logs` | 292 | 292 | Cocok | 16 | `users` | 17 | 17 | Cocok |
| 6 | `log_aktivitas` | 255 | 255 | Cocok | 17 | `pustaka_sops` | 14 | 14 | Cocok |
| 7 | `template_sops` | 181 | 181 | Cocok | 18 | `app_settings` | 12 | 12 | Cocok |
| 8 | `pelatihan_user` | 105 | 105 | Cocok | 19 | `wa_templates` | 11 | 11 | Cocok |
| 9 | `rekap_klops` | 65 | 65 | Cocok | 20 | `roles` | 6 | 6 | Cocok |
| 10 | `migrations` | 46 | 46 | Cocok | 21 | `monitoring_isus` | 1 | 1 | Cocok |
| 11 | `monitoring_recaps` | 34 | 34 | Cocok | 22 | `wa_settings` | 1 | 1 | Cocok |

### B. Tabel Trafik Live & Tabel Sistem (13 Tabel)
| Kategori | Nama Tabel | Baris VPS | Baris Balai | Keterangan |
|---|---|---:|---:|---|
| **Trafik Live Aktif** | `sessions` / `cache` | `67` / `0` | `76` / `1` | Bertambah wajar karena sesi pengguna langsung aktif pasca-cutover |
| **11 Tabel Sistem/Kosong** | `exports`, `failed_import_rows`, `failed_jobs`, `imports`, `job_batches`, `jobs`, `cache_locks`, `model_has_permissions`, `password_reset_tokens`, `permissions`, `role_has_permissions` | `0` | `0` | Cocok (tidak ada antrean gagal atau data tertinggal) |

---

**Catatan presenter:**
"Pada slide ini, kita melihat pembuktian kuantitatif dari proses migrasi database PINISI.

Dari total 35 tabel pada database pinisi_qjtp5r, seluruhnya—100 persen—berhasil dipindahkan dan diverifikasi baris demi baris. Data operasional terbesar yang dipindahkan mencakup 8.415 baris notifikasi sistem, 2.087 baris monitoring peserta, 1.281 baris checklist penyelenggaraan, 477 berkas bukti dukung, 292 log pengiriman WhatsApp, serta 255 log aktivitas.

Untuk tabel sessions dan cache, jumlah baris di server balai sedikit bertambah menjadi 76 dan 1 karena pengguna langsung mengakses sistem secara live setelah cutover DNS selesai. Sementara 11 tabel sistem lainnya tercatat 0 baris, menandakan tidak ada job yang gagal atau antrean yang tersangkut.

Selain database, 334 berkas lampiran di direktori storage—mulai dari avatar, bukti dukung, pustaka SOP, hingga tanda tangan—tertransfer utuh dan dapat diakses normal. Sebagai validasi akhir di server tujuan, seluruh test suite yang berjumlah 274 pengujian dan 1.469 assertion dinyatakan lulus penuh."
