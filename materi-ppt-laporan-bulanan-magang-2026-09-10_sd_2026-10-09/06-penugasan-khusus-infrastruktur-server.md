# Penugasan Khusus: Infrastruktur Server & Dukungan Ekosistem Digital Balai

## Penguatan Komputasi Cloud VPS & Peladen On-Premise, Pengawalan Sistem PINISI, dan Fasilitasi Operasional Kedinasan

Sebagai wujud kontribusi komprehensif terhadap ekosistem digital kedinasan di samping pengembangan modul utama web SiDAENG, saya turut diperbantukan dalam penugasan khusus strategis untuk memperkuat keandalan infrastruktur komputasi, menjamin integritas data sistem informasi, serta memfasilitasi agenda operasional di lingkungan Balai Pengembangan Kompetensi PU Wilayah VIII Makassar:

### 1. Penguatan Infrastruktur Server (Cloud VPS & Peladen On-Premise Balai)
* **Pengadaan & Alokasi Cloud VPS Mandiri:** Menyiapkan 2 (dua) unit Cloud VPS terpisah melalui Domainesia dengan konfigurasi perangkat keras identik dan akses jarak jauh terenkripsi (Termius):
  * **Proyek PINISI:** 2 Core vCPU, 2 GB High-Speed RAM, 30 GB SSD Storage (Ubuntu Server LTS, aaPanel LEMP Stack).
  * **Proyek SiArsip:** 2 Core vCPU, 2 GB High-Speed RAM, 30 GB SSD Storage (Ubuntu Server LTS, aaPanel LEMP Stack).
* **Justifikasi Teknis Pemisahan Server (Isolasi Beban dari SiDAENG):**
  * **Keterbatasan Kapasitas Server SiDAENG Eksisting:** Server SiDAENG saat ini dialokasikan khusus untuk menangani beban operasional web portal utama, *streaming signage* video resolusi tinggi, dan tautan kegiatan. Alokasi sumber daya perangkat keras server SiDAENG saat ini **belum mencukupi dan belum memenuhi standar beban agregat** untuk menampung multi-aplikasi monolitik kedinasan secara bersamaan.
  * **Mitigasi *Resource Contention* & *Out-Of-Memory (OOM)*:** Proyek PINISI melayani transaksi data pelatihan intensif, sedangkan SiArsip mengelola repositori berkas digital kearsipan. Menggabungkan kedua sistem ke server yang sama dengan SiDAENG berisiko tinggi memicu perebutan memori/CPU, lonjakan latensi (*latency spikes*), hingga potensi *crash* sistem akibat *Linux OOM Killer*.
  * **Pencegahan *Single Point of Failure (SPOF)*:** Dengan strategi isolasi beban (*workload isolation*), kegagalan atau lonjakan beban pada salah satu aplikasi tidak akan mengganggu ketersediaan layanan pada portal utama SiDAENG maupun layanan publik lainnya.
* **Deployment Aplikasi Web Pajokka di Server SiDAENG:** Melakukan konfigurasi *virtual host* web server, alokasi *environment* PHP 8.4, manajemen sertifikat SSL, dan proses *deployment* sistem aplikasi **PAJOKKA** (`https://pajokka.sidaengpumakassar.com/`) langsung pada peladen server SiDAENG untuk mendukung layanan digitalisasi Balai.
* **Instalasi aaPanel PC Server Cadangan On-Premise:** Melakukan instalasi control panel **aaPanel** pada unit PC Server cadangan kedua di ruang server kantor Balai sebagai persiapan migrasi sistem ke lingkungan Linux Ubuntu guna mendukung pencadangan data lokal dan lingkungan *staging* internal (07 Oktober 2026).

### 2. Pengawalan Teknis & Integritas Data Sistem Informasi Balai
* **Sistem Informasi Pelatihan PINISI:**
  * **Pendampingan On-Site Penyelenggara & Quality Assurance (QA) Lapangan:** Turun langsung mendatangi seksi penyelenggara pelatihan untuk mendampingi pengoperasian sistem PINISI, menyelesaikan kendala teknis secara langsung di tempat (*troubleshooting on-site*), mengamati penerapan sistem secara nyata di lapangan, serta mencatat evaluasi fitur yang belum selaras dengan alur kerja riil sebagai bagian dari fungsi *Quality Assurance* (QA) dan penyempurnaan sistem berkelanjutan.
  * **Tim IT & Operator Demonstrator Soft Launching:** Bertindak sebagai tim teknis dan operator demonstrator alur sistem pada agenda rapat *Soft Launching* Website PINISI, memaparkan alur navigasi fitur kepada pimpinan dan seluruh peserta rapat (25 September 2026).

### 3. Dukungan Sarana Prasarana & Pelaksanaan *Live Event* Kedinasan (KLOP PU)
* **Sub-Operator & Navigator Visual Talkshow Kedinasan:** Bertugas mendampingi operator utama sebagai navigator visual pada kegiatan *Talkshow SPAM Regional Mamminasata Mengalir* melalui platform streaming resmi KLOP PU, memantau keselarasan alur visual, pergantian tata letak layar, dan ketepatan penayangan materi presentasi sesuai *rundown* siaran (06 Oktober 2026).
* **Penyiapan Sarana Prasarana Teknis (Sarpras) Studio KLOP:** Melakukan penataan instalasi perangkat keras audio-visual, pencahayaan, dan perkabelan untuk mendukung kelancaran produksi rekaman program *podcast* serta *live talkshow* edukasi ke-PU-an di Balai (30 September & 02 Oktober 2026).

---

## Matriks Rekapitulasi Penugasan Khusus & Kontribusi Strategis Balai

| Bidang Fokus | Lingkup / Sistem Terkait | Uraian Aktivitas & Konfigurasi Teknis | Output & Dampak Nyata bagi Balai |
| :--- | :--- | :--- | :--- |
| **Infrastruktur Cloud** | **Cloud VPS Proyek PINISI & SiArsip** | Pengadaan 2 unit VPS (2 Core vCPU, 2GB RAM, 30GB SSD), OS Linux Ubuntu Server LTS, instalasi aaPanel via Termius | Lingkungan komputasi mandiri dan terisolasi dari beban server web SiDAENG |
| **Deployment Subdomain** | **Aplikasi PAJOKKA (`pajokka.sidaengpumakassar.com`)** | Konfigurasi virtual host server SiDAENG, environment PHP 8.4, SSL Cloudflare, dan deployment aplikasi | Layanan aplikasi PAJOKKA aktif dan dapat diakses publik dengan stabil |
| **Infrastruktur On-Premise** | **PC Server Cadangan Ruang Server** | Instalasi control panel aaPanel pada unit PC Server cadangan kedua di ruang server Balai | Kesiapan peladen pencadangan data (*backup*) & lingkungan *staging* internal Linux |
| **Sistem Informasi Diklat** | **Sistem PINISI Bapekom VIII** | Pendampingan on-site seksi penyelenggara, troubleshooting langsung, observasi lapangan, evaluasi QA, & demo soft launching | Pendampingan teknis intensif, mitigasi kendala operasional, & peningkatan kualitas sistem (QA) |
| **Operasional Event** | **Platform Streaming KLOP PU** | Sub-operator / navigator visual materi Talkshow SPAM Mamminasata & penyiapan sarpras podcast | Kelancaran siaran langsung kedinasan & diseminasi program infrastruktur air minum |

---

## Bukti Dokumentasi & Pelaksanaan Penugasan Lapangan

![Kontrol Panel aaPanel Cloud VPS PINISI dan SiArsip](screenshots/06-aapanel-cloud-vps.png)
*(Slot Dokumentasi 1: Tangkapan layar antarmuka kontrol panel aaPanel pada Cloud VPS Ubuntu: alokasi 2 Core CPU, 2GB RAM, 30GB SSD, konfigurasi LEMP stack, dan pemantauan beban sistem)*

![Kontrol Panel aaPanel Server Cadangan Ruang Server Balai](screenshots/06-aapanel-server-cadangan-lokal.png)
*(Slot Dokumentasi 2: Tangkapan layar antarmuka kontrol panel aaPanel pada unit PC Server cadangan Linux di ruang server Balai Bapekom PU Wilayah VIII Makassar)*

![Dokumentasi Fisik Penataan & Pengkabelan Server di Ruang Server Balai](screenshots/06-ruang-server-dan-jaringan-fisik.png)
*(Slot Dokumentasi 3: Foto dokumentasi fisik perangkat PC server cadangan di ruang server Balai, instalasi OS Linux dan aaPanel bersama tim IT, serta dukungan teknis operasional Balai)*

---

**Catatan presenter:**
"Bapak, Ibu, dan teman-teman sekalian yang saya hormati, sebagai penutup pemaparan laporan kemajuan magang periode kedua ini, perkenankan saya menyampaikan penugasan khusus dan kontribusi strategis yang saya laksanakan untuk mendukung kelancaran ekosistem teknologi informasi dan operasional di Balai Pengembangan Kompetensi PU Wilayah VIII Makassar.

Penugasan ini mencakup tiga bidang fokus utama: pertama penguatan infrastruktur komputasi server, kedua pendampingan teknis sistem informasi kedinasan, dan ketiga dukungan operasional sarana siaran kedinasan.

Bidang fokus pertama adalah infrastruktur server. Untuk menjamin keandalan sistem PINISI dan SiArsip, saya menyiapkan dua unit Cloud VPS mandiri dengan spesifikasi masing-masing 2 Core vCPU, RAM 2 Gigabyte, dan penyimpanan 30 Gigabyte SSD berbasis Linux Ubuntu Server dan control panel aaPanel. 
Mengapa kedua sistem ini tidak digabung ke dalam server portal SiDAENG? Pertimbangan utamanya adalah kapasitas dan keandalan. Server SiDAENG saat ini difokuskan untuk menangani trafik web portal utama, tayangan streaming TV digital signage, dan tautan kegiatan. Kapasitas perangkat kerasnya belum memadai untuk menampung multi-aplikasi monolitik sekaligus. Jika dipaksakan bergabung, risiko perebutan sumber daya memori dan crash akibat kehabisan memori (Out-Of-Memory) sangat besar. Dengan isolasi beban kerja pada Cloud VPS mandiri, kita mengeliminasi Single Point of Failure sehingga stabilitas seluruh sistem terjamin.
Selain penyiapan Cloud VPS, pada server SiDAENG saya juga melakukan konfigurasi virtual host dan mendeploy aplikasi web PAJOKKA pada subdomain resmi pajokka.sidaengpumakassar.com dengan lingkungan PHP 8.4 dan proteksi SSL. Di ranah peladen on-premise kantor Balai, saya juga menginstalasi kontrol panel aaPanel pada PC server cadangan di ruang server untuk memfasilitasi pencadangan data lokal dan lingkungan staging internal.

Bidang fokus kedua adalah pengawalan teknis sistem informasi Balai. Pada sistem PINISI, peran saya tidak hanya di balik meja; saya sering terjun langsung mendatangi rekan-rekan seksi penyelenggara pelatihan untuk mendampingi penggunaan sistem secara langsung dan menyelesaikan kendala teknis saat itu juga (troubleshooting on-site). Saya mengamati bagaimana sistem ini diterapkan secara nyata di lapangan oleh penyelenggara, lalu mencatat seluruh evaluasi apabila ditemukan alur atau fitur yang belum sesuai dengan kebutuhan kerja lapangan, yang kami dokumentasikan sebagai fungsi Quality Assurance (QA) demi penyempurnaan sistem yang berkelanjutan. Selain itu, saya juga dipercaya bertindak sebagai tim IT dan operator demonstrator alur fitur pada rapat soft launching website PINISI.

Bidang fokus ketiga adalah dukungan sarana prasarana dan siaran langsung kedinasan. Saya bertugas sebagai sub-operator dan navigator visual materi presentasi pada siaran Talkshow SPAM Regional Mamminasata Mengalir melalui platform KLOP PU, serta membantu penyiapan sarana audio-visual untuk produksi rekaman podcast edukasi kedinasan di Balai.

Seluruh rekapitulasi penugasan ini telah terangkum secara sistematis pada tabel matriks di hadapan Bapak/Ibu sekalian, didukung dokumentasi konfigurasi sistem dan kegiatan lapangan.

Demikian seluruh rangkaian laporan kemajuan magang periode kedua, baik pengembangan fitur modul utama CMS SiDAENG maupun penugasan khusus penguatan infrastruktur dan sistem kedinasan Balai. Terima kasih yang sebesar-besarnya atas perhatian, arahan, dan dukungan Bapak, Ibu, dan teman-teman sekalian. Waktu selanjutnya saya kembalikan kepada forum untuk sesi diskusi dan tanya jawab."