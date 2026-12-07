import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from PIL import Image

def generate_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Official BPSDM PUPR Brand Palette from WhatsApp Image 2026-11-05 at 16.28.03.jpeg
    C_CANVAS_BG = RGBColor(122, 158, 202)   # #7A9ECA - Cornflower / Pastel Slate Blue
    C_CREAM = RGBColor(246, 240, 223)       # #F6F0DF - Broken White / Warm Cream
    C_NAVY_DEEP = RGBColor(44, 62, 107)     # #2C3E6B - Deep Navy Blue
    C_NAVY_DARKER = RGBColor(26, 38, 66)    # #1A2642 - Extra Deep Navy
    C_GOLD_AMBER = RGBColor(234, 182, 48)   # #EAB630 - Golden Yellow / Amber PU
    C_GOLD_TXT = RGBColor(146, 64, 14)      # #92400E - Dark Amber Gold
    C_WHITE = RGBColor(255, 255, 255)
    C_CARD_BORDER = RGBColor(218, 225, 235) # #DAE1EB - Soft Neutral Border
    C_TEXT_DARK = RGBColor(30, 41, 59)      # #1E293B - Slate 800
    C_TEXT_MUTED = RGBColor(100, 116, 139)  # #64748B - Muted Slate

    BASE_DIR = r"D:\MyProgram\maganghub-report-scraper\materi-ppt-laporan-bulanan-magang-2026-10-12_sd_2026-11-06"
    IMG_DIR = os.path.join(BASE_DIR, "screenshots")

    def apply_canvas_background(slide):
        bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg_shape.fill.solid()
        bg_shape.fill.fore_color.rgb = C_CANVAS_BG
        bg_shape.line.fill.background()
        return bg_shape

    def add_brand_header(slide, badge_text, title_text, subtitle_text, slide_num):
        apply_canvas_background(slide)

        # Header Instansi Top Bar
        tx_hdr_left = slide.shapes.add_textbox(Inches(0.8), Inches(0.18), Inches(4.5), Inches(0.24))
        tf_hl = tx_hdr_left.text_frame
        tf_hl.margin_left = tf_hl.margin_top = tf_hl.margin_right = tf_hl.margin_bottom = 0
        p_hl = tf_hl.paragraphs[0]
        p_hl.text = "PU CORPORATE UNIVERSITY"
        p_hl.font.name = "Segoe UI"
        p_hl.font.size = Pt(8.5)
        p_hl.font.bold = True
        p_hl.font.color.rgb = C_CREAM

        tx_hdr_right = slide.shapes.add_textbox(Inches(5.5), Inches(0.18), Inches(7.033), Inches(0.24))
        tf_hr = tx_hdr_right.text_frame
        tf_hr.margin_left = tf_hr.margin_top = tf_hr.margin_right = tf_hr.margin_bottom = 0
        p_hr = tf_hr.paragraphs[0]
        p_hr.alignment = PP_ALIGN.RIGHT
        p_hr.text = "KEMENTERIAN PEKERJAAN UMUM  •  BPSDM BAPEKOM WILAYAH VIII MAKASSAR"
        p_hr.font.name = "Segoe UI"
        p_hr.font.size = Pt(8.5)
        p_hr.font.bold = True
        p_hr.font.color.rgb = C_CREAM

        # Top divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.44), Inches(11.733), Inches(0.015))
        line.fill.solid()
        line.fill.fore_color.rgb = C_CREAM
        line.line.fill.background()

        # Pill Badge
        if badge_text:
            badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.52), Inches(3.8), Inches(0.25))
            badge.fill.solid()
            badge.fill.fore_color.rgb = C_GOLD_AMBER
            badge.line.fill.background()
            tf_b = badge.text_frame
            tf_b.word_wrap = False
            tf_b.margin_left = Inches(0.12)
            tf_b.margin_top = Inches(0.02)
            p_b = tf_b.paragraphs[0]
            p_b.text = badge_text.upper()
            p_b.font.name = "Segoe UI"
            p_b.font.size = Pt(8.5)
            p_b.font.bold = True
            p_b.font.color.rgb = C_NAVY_DARKER

        # Slide Main Title (DM Serif Display / Georgia, ALL-CAPS, White)
        tx_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.82), Inches(11.733), Inches(0.55))
        tf_t = tx_title.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text.upper()
        p_t.font.name = "Georgia"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = C_WHITE

        # Subtitle
        if subtitle_text:
            tx_sub = slide.shapes.add_textbox(Inches(0.8), Inches(1.42), Inches(11.733), Inches(0.24))
            tf_s = tx_sub.text_frame
            tf_s.word_wrap = True
            tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
            p_s = tf_s.paragraphs[0]
            p_s.text = subtitle_text
            p_s.font.name = "Segoe UI"
            p_s.font.size = Pt(8.5)
            p_s.font.color.rgb = C_CREAM

        # Footer
        tx_foot = slide.shapes.add_textbox(Inches(0.8), Inches(7.22), Inches(11.733), Inches(0.20))
        tf_f = tx_foot.text_frame
        tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
        p_f = tf_f.paragraphs[0]
        p_f.text = f"Laporan Bulanan Magang Periode 3 (12 Okt – 06 Nov 2026)  •  Halaman {slide_num} dari 6  •  SiDAENG v2.0 & PINISI 8"
        p_f.font.name = "Segoe UI"
        p_f.font.size = Pt(7.5)
        p_f.font.color.rgb = C_CREAM

    def add_card_image(slide, img_path, left, top, width, height, caption_title, caption_desc=None, bg_color=C_WHITE):
        if not os.path.exists(img_path):
            print(f"Warning: Image not found: {img_path}")
            return None

        # Container Card with Soft Border
        container = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        container.fill.solid()
        container.fill.fore_color.rgb = bg_color
        container.line.color.rgb = C_CARD_BORDER
        container.line.width = Pt(1)

        pad = Inches(0.04)
        inner_w = width - (pad * 2)
        inner_h = height - (pad * 2)

        with Image.open(img_path) as im:
            img_w, img_h = im.size
        aspect = img_w / img_h
        box_aspect = inner_w / inner_h

        if aspect > box_aspect:
            fit_w = inner_w
            fit_h = inner_w / aspect
            fit_x = left + pad
            fit_y = top + pad + (inner_h - fit_h) / 2
        else:
            fit_h = inner_h
            fit_w = inner_h * aspect
            fit_x = left + pad + (inner_w - fit_w) / 2
            fit_y = top + pad

        slide.shapes.add_picture(img_path, fit_x, fit_y, width=fit_w, height=fit_h)

        # Caption text below
        cap_y = top + height + Inches(0.03)
        tx_c = slide.shapes.add_textbox(left, cap_y, width, Inches(0.24))
        tf_c = tx_c.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0

        p = tf_c.paragraphs[0]
        p.text = caption_title
        p.font.name = "Segoe UI"
        p.font.size = Pt(8)
        p.font.bold = True
        p.font.color.rgb = C_WHITE

        if caption_desc:
            p2 = tf_c.add_paragraph()
            p2.text = caption_desc
            p2.font.name = "Segoe UI"
            p2.font.size = Pt(7.5)
            p2.font.color.rgb = C_CREAM
            p2.space_before = Pt(1)

    # ==========================================
    # SLIDE 1: COVER
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    add_brand_header(s1, "Laporan Bulanan Magang • Periode 3",
                     "Evaluasi Kinerja & Pengembangan Sistem Informasi Kedinasan SiDAENG v2.0",
                     "Fokus Rekayasa Perangkat Lunak, Integrasi SSO Ekosistem Balai, dan Modernisasi Layanan Kedinasan", 1)

    card_l1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l1.fill.solid()
    card_l1.fill.fore_color.rgb = C_CREAM
    card_l1.line.color.rgb = C_CARD_BORDER
    card_l1.line.width = Pt(1)

    tf_l1 = card_l1.text_frame
    tf_l1.word_wrap = True
    tf_l1.margin_left = tf_l1.margin_right = tf_l1.margin_top = Inches(0.22)

    p = tf_l1.paragraphs[0]
    p.text = "IDENTITAS LAPORAN & PELAKSANA TEKNIS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    items_s1 = [
        ("Pelaksana Teknis", "Syahril Akbar (NIM / Identitas Pengembang Web)"),
        ("Unit Penempatan", "BPSDM Bapekom PUPR Wilayah VIII Makassar"),
        ("Rentang Periode", "12 Oktober 2026 – 06 November 2026 (Periode 3)"),
        ("Fokus Pelaporan", "Rekayasa Perangkat Lunak, Integrasi SSO, Otomasi"),
        ("Basis Solusi", "100% On-Premises & Open-Source (Zero Subscription)")
    ]
    for lbl, val in items_s1:
        p_lbl = tf_l1.add_paragraph()
        p_lbl.text = f"• {lbl}:"
        p_lbl.font.name = "Segoe UI"
        p_lbl.font.size = Pt(8.5)
        p_lbl.font.bold = True
        p_lbl.font.color.rgb = C_NAVY_DEEP
        p_lbl.space_before = Pt(5)

        p_val = tf_l1.add_paragraph()
        p_val.text = f"   {val}"
        p_val.font.name = "Segoe UI"
        p_val.font.size = Pt(8)
        p_val.font.color.rgb = C_TEXT_DARK

    p_kpi_title = tf_l1.add_paragraph()
    p_kpi_title.text = "RINGKASAN METRIK BULANAN"
    p_kpi_title.font.name = "Segoe UI"
    p_kpi_title.font.size = Pt(9.5)
    p_kpi_title.font.bold = True
    p_kpi_title.font.color.rgb = C_NAVY_DEEP
    p_kpi_title.space_before = Pt(8)

    p_kpi1 = tf_l1.add_paragraph()
    p_kpi1.text = "✔ 20 Hari Kerja Efektif (100% Kehadiran Terverifikasi)"
    p_kpi1.font.name = "Segoe UI"
    p_kpi1.font.size = Pt(8)
    p_kpi1.font.color.rgb = C_TEXT_DARK
    p_kpi1.space_before = Pt(2)

    p_kpi2 = tf_l1.add_paragraph()
    p_kpi2.text = "✔ 6 Rumpun Deliverables Produksi SiDAENG v2.0 Rilis"
    p_kpi2.font.name = "Segoe UI"
    p_kpi2.font.size = Pt(8)
    p_kpi2.font.color.rgb = C_TEXT_DARK
    p_kpi2.space_before = Pt(2)

    p_kpi3 = tf_l1.add_paragraph()
    p_kpi3.text = "✔ 275+ Unit Tests Terverifikasi Otomatis di CI"
    p_kpi3.font.name = "Segoe UI"
    p_kpi3.font.size = Pt(8)
    p_kpi3.font.bold = True
    p_kpi3.font.color.rgb = C_GOLD_TXT
    p_kpi3.space_before = Pt(2)

    add_card_image(s1, os.path.join(IMG_DIR, "02-dashboard-admin.png"),
                   Inches(5.7), Inches(1.78), Inches(6.8), Inches(4.75),
                   "Gambar 1.1: Dashboard Pengendali Utama SiDAENG Kementerian PU Wilayah VIII Makassar",
                   "Pusat navigasi layanan balai, statistik trafik real-time, monitoring pos jaga, dan integrasi modul.")

    # ==========================================
    # SLIDE 2: SSO & IDENTITY PROVIDER
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_brand_header(s2, "Modul 01 • Identitas & Akses Terpusat",
                     "Arsitektur Autentikasi Terpusat (OAuth2 SSO) & Direktori Pegawai",
                     "Implementasi Identity Provider (IdP) Terpusat Berbasis OAuth 2.0 Laravel Passport untuk Ekosistem Balai", 2)

    card_l2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l2.fill.solid()
    card_l2.fill.fore_color.rgb = C_CREAM
    card_l2.line.color.rgb = C_CARD_BORDER
    card_l2.line.width = Pt(1)

    tf_l2 = card_l2.text_frame
    tf_l2.word_wrap = True
    tf_l2.margin_left = tf_l2.margin_right = tf_l2.margin_top = Inches(0.22)

    p = tf_l2.paragraphs[0]
    p.text = "PILAR ARSITEKTUR IDENTITY PROVIDER"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    features_s2 = [
        ("Fondasi OAuth2 Laravel Passport (/oauth/*)",
         "Authorization Code Grant with PKCE sebagai gerbang identitas tunggal bagi seluruh aplikasi satelit (DON'T FORGET, PINISI 8)."),
        ("Konsol Manajemen Klien OAuth (/admin/oauth-clients)",
         "Pembuatan kredensial client_id, regenerasi rahasia atomik, is_first_party silent approval, dan redirect URI terisolasi ketat."),
        ("Autentikasi Multi-Identitas & Keamanan Sesi",
         "Login fleksibel via NIP 18 digit atau Email Resmi Kedinasan dengan throttling rate-limit dan cookie terisolasi."),
        ("Endpoint API Direktori Pegawai (/api/v1/sso/*)",
         "Endpoint GET /api/v1/sso/me dan M2M GET /api/v1/sso/directory untuk sinkronisasi profil pegawai otomatis tanpa replikasi data.")
    ]
    for title, desc in features_s2:
        p_t = tf_l2.add_paragraph()
        p_t.text = f"• {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(8.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DEEP
        p_t.space_before = Pt(6)

        p_d = tf_l2.add_paragraph()
        p_d.text = f"   {desc}"
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(8)
        p_d.font.color.rgb = C_TEXT_DARK

    add_card_image(s2, os.path.join(IMG_DIR, "01-login-sso-multi-identity.png"),
                   Inches(5.7), Inches(1.78), Inches(6.8), Inches(2.15),
                   "Gambar 2.1: Gerbang Autentikasi Multi-Identitas SiDAENG (Email PU / NIP 18 Digit)")

    add_card_image(s2, os.path.join(IMG_DIR, "03-sso-oauth-clients.png"),
                   Inches(5.7), Inches(4.42), Inches(6.8), Inches(2.15),
                   "Gambar 2.2: Konsol Manajemen Klien OAuth 2.0 Laravel Passport (/admin/oauth-clients)")

    # ==========================================
    # SLIDE 3: BUKU TAMU & POS KEAMANAN
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_brand_header(s3, "Modul 02 & 04 • Operasional Pos Jaga & Tamu",
                     "Digitalisasi Pos Keamanan, Buku Tamu Mandiri, & Akses Cepat PWA",
                     "Modernisasi Pencatatan Tamu Kedinasan di Pos Jaga Menggunakan Kiosk Tablet PWA Terintegrasi Kamera Identitas", 3)

    card_l3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l3.fill.solid()
    card_l3.fill.fore_color.rgb = C_CREAM
    card_l3.line.color.rgb = C_CARD_BORDER
    card_l3.line.width = Pt(1)

    tf_l3 = card_l3.text_frame
    tf_l3.word_wrap = True
    tf_l3.margin_left = tf_l3.margin_right = tf_l3.margin_top = Inches(0.22)

    p = tf_l3.paragraphs[0]
    p.text = "FITUR POS KEAMANAN & PWA"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    features_s3 = [
        ("Konsol Operasional Pos Satpam (/pos)",
         "Antarmuka ringkas khusus tablet/desktop pos dengan 4 tab kerja: Tamu Aktif, Menunggu Verifikasi, Riwayat, dan Semua Data."),
        ("Alur Check-in & Check-out Terstruktur",
         "Alokasi fisik Nomor Kartu Visitor, pencatatan otomatis check_in_at/check_out_at, dan kalkulasi durasi kunjungan presisi."),
        ("Buku Tamu Mandiri Berfoto Anti-RCE (/buku-tamu)",
         "Registrasi mandiri tamu berfoto dengan validasi keamanan biner getimagesizefromstring() untuk cegah penyusupan skrip berbahaya."),
        ("Progressive Web App (PWA) Standalone",
         "Dukungan Add to Home Screen tanpa store eksternal, mode layar mandiri standalone, dan service-worker offline fallback.")
    ]
    for title, desc in features_s3:
        p_t = tf_l3.add_paragraph()
        p_t.text = f"• {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(8.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DEEP
        p_t.space_before = Pt(6)

        p_d = tf_l3.add_paragraph()
        p_d.text = f"   {desc}"
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(8)
        p_d.font.color.rgb = C_TEXT_DARK

    gw = Inches(3.3)
    gh = Inches(2.1)

    add_card_image(s3, os.path.join(IMG_DIR, "04-pos-keamanan-console.png"),
                   Inches(5.7), Inches(1.78), gw, gh,
                   "Gambar 3.1: Konsol Pos Jaga Satpam (/pos)")

    add_card_image(s3, os.path.join(IMG_DIR, "05-pos-keamanan-riwayat-tamu.png"),
                   Inches(9.2), Inches(1.78), gw, gh,
                   "Gambar 3.2: Riwayat Tamu & Filter Waktu (/pos?status=all)")

    add_card_image(s3, os.path.join(IMG_DIR, "06-buku-tamu-mandiri.png"),
                   Inches(5.7), Inches(4.42), gw, gh,
                   "Gambar 3.3: Buku Tamu Mandiri Berfoto (/buku-tamu)")

    add_card_image(s3, os.path.join(IMG_DIR, "08-poster-qr-buku-tamu.png"),
                   Inches(9.2), Inches(4.42), gw, gh,
                   "Gambar 3.4: Stand Akrilik QR Pintu Masuk Balai")

    # ==========================================
    # SLIDE 4: STATISTIK & HELPDESK
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_brand_header(s4, "Modul 03 & 05 • Analitik & Layanan Interaksi",
                     "Pemantau Statistik Pengunjung & Layanan Helpdesk Aduan Publik",
                     "Engine Pelacakan Trafik Pengunjung Tanpa Cookie Pihak Ketiga dan Sistem Tiket Layanan Publik Standar Nasional", 4)

    card_l4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l4.fill.solid()
    card_l4.fill.fore_color.rgb = C_CREAM
    card_l4.line.color.rgb = C_CARD_BORDER
    card_l4.line.width = Pt(1)

    tf_l4 = card_l4.text_frame
    tf_l4.word_wrap = True
    tf_l4.margin_left = tf_l4.margin_right = tf_l4.margin_top = Inches(0.22)

    p = tf_l4.paragraphs[0]
    p.text = "ANALITIK TRAFIK & HELPDESK"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    features_s4 = [
        ("Pencatatan Presisi (VisitorTrackerService)",
         "Middleware penangkap rute, kategori perangkat, dan hashing satu arah IP address (salted SHA-256) untuk jaminan privasi data."),
        ("Pita Metrik Publik (Sleek Ribbon Footer)",
         "Ringkasan metrik statistik real-time di footer portal publik (Total Kunjungan, Hari Ini, Bulan Ini, dan Pengguna Online)."),
        ("Pengekspor Excel Mandiri (Streaming OpenXML)",
         "Generate spreadsheet .xlsx resmi tanpa modul pihak ketiga berbayar, hemat RAM server, dan siap audit."),
        ("Helpdesk Ber-Tiket Unik (#HD-YYMMDD-XXX)",
         "Form aduan publik otomatis menerbitkan nomor tiket resmi, integrasi WhatsApp direct dispatch, dan pelacakan status terbuka (/helpdesk/status).")
    ]
    for title, desc in features_s4:
        p_t = tf_l4.add_paragraph()
        p_t.text = f"• {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(8.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DEEP
        p_t.space_before = Pt(6)

        p_d = tf_l4.add_paragraph()
        p_d.text = f"   {desc}"
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(8)
        p_d.font.color.rgb = C_TEXT_DARK

    add_card_image(s4, os.path.join(IMG_DIR, "09-statistik-pengunjung-admin.png"),
                   Inches(5.7), Inches(1.78), Inches(6.8), Inches(1.85),
                   "Gambar 4.1: Panel Administrator Analitik Pengunjung (/admin/visitors)")

    add_card_image(s4, os.path.join(IMG_DIR, "10-footer-ribbon-statistik-pengunjung.png"),
                   Inches(5.7), Inches(3.96), Inches(6.8), Inches(0.58),
                   "Gambar 4.2: Ribbon Footer Metrik Live Portal SiDAENG (Total Kunjungan & Trafik Real-time)")

    add_card_image(s4, os.path.join(IMG_DIR, "11-helpdesk-status-tracking.png"),
                   Inches(5.7), Inches(4.88), Inches(3.3), Inches(1.80),
                   "Gambar 4.3: Pelacakan Status Tiket (/helpdesk/status)")

    add_card_image(s4, os.path.join(IMG_DIR, "12-admin-helpdesk-contact-messages.png"),
                   Inches(9.2), Inches(4.88), Inches(3.3), Inches(1.80),
                   "Gambar 4.4: Pusat Kendali Pengaduan (/admin/contacts)")

    # ==========================================
    # SLIDE 5: WHATSAPP GATEWAY
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_brand_header(s5, "Modul 06 • Otomasi Notifikasi Kedinasan",
                     "Otomasi Notifikasi WhatsApp Gateway PINISI 8 (Self-Hosted Bot)",
                     "Microservice Notifikasi Mandiri Berbasis Baileys Socket Node.js Port 3001 & Pengawas Proses Lintas Platform", 5)

    card_l5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l5.fill.solid()
    card_l5.fill.fore_color.rgb = C_CREAM
    card_l5.line.color.rgb = C_CARD_BORDER
    card_l5.line.width = Pt(1)

    tf_l5 = card_l5.text_frame
    tf_l5.word_wrap = True
    tf_l5.margin_left = tf_l5.margin_right = tf_l5.margin_top = Inches(0.22)

    p = tf_l5.paragraphs[0]
    p.text = "ARSITEKTUR WHATSAPP GATEWAY"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    features_s5 = [
        ("Daemon Service 100% Mandiri (Baileys WebSocket)",
         "Microservice Node.js port lokal 3001 tanpa API pihak ketiga berbayar (zero subscription), eliminasi risiko kebocoran data kontak pegawai."),
        ("Pengawas Proses Lintas Platform (ProcessManager)",
         "Kompatibel Windows Server (tasklist) dan Linux (/proc/{pid}) dengan monitoring kesehatan, QR pairing, dan auto-restart."),
        ("WhatsAppDispatcher & Etika Jam Kedinasan",
         "Pengiriman notifikasi otomatis terpicu peristiwa PINISI 8 dengan proteksi jam hening (21.00 - 06.00 WITA)."),
        ("Deduplikasi Pesan & Debounce Anti-Spam",
         "Pencegahan pesan ganda berbasis riwayat WaLog hari ini dan cooldown jeda 10 detik guna mencegah pemblokiran nomor dinas.")
    ]
    for title, desc in features_s5:
        p_t = tf_l5.add_paragraph()
        p_t.text = f"• {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(8.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DEEP
        p_t.space_before = Pt(5)

        p_d = tf_l5.add_paragraph()
        p_d.text = f"   {desc}"
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(8)
        p_d.font.color.rgb = C_TEXT_DARK

    p_spec_title = tf_l5.add_paragraph()
    p_spec_title.text = "SPESIFIKASI TEKNIKAL MICROSERVICE"
    p_spec_title.font.name = "Segoe UI"
    p_spec_title.font.size = Pt(9.5)
    p_spec_title.font.bold = True
    p_spec_title.font.color.rgb = C_NAVY_DEEP
    p_spec_title.space_before = Pt(7)

    specs_s5 = [
        ("Runtime Service", "Node.js v20 LTS + PM2 Fork Daemon"),
        ("Socket Engine", "Baileys v6.7 Multi-Device WebSocket (Port 3001)"),
        ("Keamanan Payload", "Signal Protocol E2EE & Token REST Lokal"),
        ("Mekanisme Anti-Ban", "Cooldown Jeda 10 Detik & Jam Hening Kedinasan")
    ]
    for slbl, sval in specs_s5:
        ps = tf_l5.add_paragraph()
        ps.text = f"✔ {slbl}: {sval}"
        ps.font.name = "Segoe UI"
        ps.font.size = Pt(7.5)
        ps.font.color.rgb = C_NAVY_DEEP
        ps.space_before = Pt(1.5)

    # Flowchart Visual Container (Top Right - Deep Navy Card #2C3E6B)
    flow_container = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.7), Inches(1.78), Inches(6.8), Inches(1.68))
    flow_container.fill.solid()
    flow_container.fill.fore_color.rgb = C_NAVY_DEEP
    flow_container.line.fill.background()

    tx_fht = s5.shapes.add_textbox(Inches(5.85), Inches(1.86), Inches(6.5), Inches(0.26))
    tf_fht = tx_fht.text_frame
    tf_fht.margin_left = tf_fht.margin_top = tf_fht.margin_right = tf_fht.margin_bottom = 0
    pfht = tf_fht.paragraphs[0]
    pfht.text = "PIPELINE ALUR DISPATCHER & DAEMON BAILEYS"
    pfht.font.name = "Segoe UI"
    pfht.font.size = Pt(9.5)
    pfht.font.bold = True
    pfht.font.color.rgb = C_GOLD_AMBER

    step_chips = [
        ("1. Event Triggers", "Tamu / Sandi / Tiket"),
        ("2. Dispatcher Queue", "WaLog SHA-256 & Jam Hening"),
        ("3. REST Client", "HTTP POST localhost:3001"),
        ("4. Baileys Daemon", "Socket Multi-Device Kirim")
    ]
    chip_w = Inches(1.48)
    chip_h = Inches(0.92)
    chip_gap = Inches(0.18)
    chip_y = Inches(2.22)

    for idx, (stitle, ssub) in enumerate(step_chips):
        cx = Inches(5.85) + idx * (chip_w + chip_gap)
        cbox = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, chip_y, chip_w, chip_h)
        cbox.fill.solid()
        cbox.fill.fore_color.rgb = C_NAVY_DARKER
        cbox.line.color.rgb = C_GOLD_AMBER
        cbox.line.width = Pt(1)

        tfc = cbox.text_frame
        tfc.word_wrap = True
        tfc.margin_left = tfc.margin_right = Inches(0.08)
        tfc.margin_top = Inches(0.08)
        pc1 = tfc.paragraphs[0]
        pc1.text = stitle
        pc1.font.name = "Segoe UI"
        pc1.font.size = Pt(7.5)
        pc1.font.bold = True
        pc1.font.color.rgb = C_WHITE

        pc2 = tfc.add_paragraph()
        pc2.text = ssub
        pc2.font.name = "Segoe UI"
        pc2.font.size = Pt(7)
        pc2.font.color.rgb = C_CREAM
        pc2.space_before = Pt(2)

        # Draw connecting arrow between chips
        if idx < len(step_chips) - 1:
            arr_x = cx + chip_w + Inches(0.03)
            tx_arr = s5.shapes.add_textbox(arr_x, chip_y + Inches(0.30), Inches(0.13), Inches(0.30))
            tf_arr = tx_arr.text_frame
            tf_arr.margin_left = tf_arr.margin_top = tf_arr.margin_right = tf_arr.margin_bottom = 0
            pa = tf_arr.paragraphs[0]
            pa.text = "➔"
            pa.font.name = "Segoe UI"
            pa.font.size = Pt(10)
            pa.font.bold = True
            pa.font.color.rgb = C_GOLD_AMBER

    add_card_image(s5, os.path.join(IMG_DIR, "13-admin-settings.png"),
                   Inches(5.7), Inches(3.80), Inches(6.8), Inches(2.88),
                   "Gambar 5.1: Panel Pengaturan Sistem & Integrasi Service Kedinasan (/admin/settings)")

    # ==========================================
    # SLIDE 6: PENUGASAN KHUSUS & INFRASTRUKTUR
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_brand_header(s6, "Penugasan Khusus & Tata Kelola Balai",
                     "Penugasan Khusus: Migrasi Cloud Drive PU, Operasional Balai, & Keandalan Sistem",
                     "Pendampingan Migrasi Nextcloud Virtual Files, Operator Multimedia Diklat, dan Pemulihan Server Mandiri", 6)

    card_l6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.78), Inches(4.6), Inches(5.30))
    card_l6.fill.solid()
    card_l6.fill.fore_color.rgb = C_CREAM
    card_l6.line.color.rgb = C_CARD_BORDER
    card_l6.line.width = Pt(1)

    tf_l6 = card_l6.text_frame
    tf_l6.word_wrap = True
    tf_l6.margin_left = tf_l6.margin_right = tf_l6.margin_top = Inches(0.22)

    p = tf_l6.paragraphs[0]
    p.text = "CAKUPAN TUGAS KHUSUS KEDINASAN"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_NAVY_DEEP

    features_s6 = [
        ("Migrasi Cloud Kemenpu Drive PU (Nextcloud)",
         "Integrasi akun SSO pada Nextcloud Desktop dengan fitur Virtual Files & Free up space, hemat memori laptop puluhan GB."),
        ("Pencadangan Email Kedinasan Terstruktur",
         "Konfigurasi profil Mozilla Thunderbird untuk arsip email kedinasan offline dan pembagian antrean bandwidth kantor."),
        ("Operator Teknis Multimedia Kegiatan Balai",
         "Operator tata suara, proyektor, jaringan LAN/Wi-Fi, dan materi presentasi pada Pembukaan Pelatihan Gedung & Evaluasi MagangHub."),
        ("Penguatan Keandalan Server Fisik Balai",
         "Penyetelan instruksi daya BIOS & skrip daemon autostart sistem operasi lokal agar server web pulih mandiri pasca pemadaman listrik.")
    ]
    for title, desc in features_s6:
        p_t = tf_l6.add_paragraph()
        p_t.text = f"• {title}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(8.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY_DEEP
        p_t.space_before = Pt(5)

        p_d = tf_l6.add_paragraph()
        p_d.text = f"   {desc}"
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(8)
        p_d.font.color.rgb = C_TEXT_DARK

    p_audit_title = tf_l6.add_paragraph()
    p_audit_title.text = "SPESIFIKASI OPERASIONAL & AUDIT"
    p_audit_title.font.name = "Segoe UI"
    p_audit_title.font.size = Pt(9.5)
    p_audit_title.font.bold = True
    p_audit_title.font.color.rgb = C_NAVY_DEEP
    p_audit_title.space_before = Pt(7)

    specs_s6 = [
        ("Kapasitas Drive PU", "1.2 TB Berkas Kedinasan Terstruktur Virtual Files"),
        ("Pencadangan Email", "Arsip Offline Thunderbird Aman"),
        ("Kehandalan Server", "Zero Downtime Pasca Pemadaman Listrik"),
        ("Tingkat Kesiapan", "100% Modul Live Siap Operasional Balai")
    ]
    for albl, aval in specs_s6:
        pa = tf_l6.add_paragraph()
        pa.text = f"✔ {albl}: {aval}"
        pa.font.name = "Segoe UI"
        pa.font.size = Pt(7.5)
        pa.font.color.rgb = C_NAVY_DEEP
        pa.space_before = Pt(1.5)

    add_card_image(s6, os.path.join(IMG_DIR, "07-admin-guest-books.png"),
                   Inches(5.7), Inches(1.78), Inches(6.8), Inches(2.40),
                   "Gambar 6.1: Panel Rekapitulasi Data Tamu Kedinasan Admin (/admin/guest-books)")

    card_stat6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.7), Inches(4.58), Inches(6.8), Inches(2.25))
    card_stat6.fill.solid()
    card_stat6.fill.fore_color.rgb = C_NAVY_DEEP
    card_stat6.line.fill.background()

    tx_it = s6.shapes.add_textbox(Inches(5.9), Inches(4.68), Inches(6.4), Inches(0.26))
    tf_it = tx_it.text_frame
    tf_it.margin_left = tf_it.margin_top = tf_it.margin_right = tf_it.margin_bottom = 0
    pit = tf_it.paragraphs[0]
    pit.text = "VERIFIKASI INTEGRITAS SISTEM AKHIR"
    pit.font.name = "Segoe UI"
    pit.font.size = Pt(9.5)
    pit.font.bold = True
    pit.font.color.rgb = C_GOLD_AMBER

    matrix_items = [
        ("13 Tangkapan Layar", "Seluruh modul produksi terverifikasi lengkap."),
        ("275+ Unit Tests", "Passing (Green state pada CI automated suite)."),
        ("100% Open-Source", "Solusi on-premises mandiri tanpa subscription."),
        ("Siap Operasional", "Modul SiDAENG v2.0 & PINISI 8 live kedinasan.")
    ]
    mw = Inches(3.1)
    mh = Inches(0.68)
    m_lefts = [Inches(5.9), Inches(9.2)]
    m_tops = [Inches(5.08), Inches(5.84)]

    for i, (mtitle, msub) in enumerate(matrix_items):
        mx = m_lefts[i % 2]
        my = m_tops[i // 2]
        mbox = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, mx, my, mw, mh)
        mbox.fill.solid()
        mbox.fill.fore_color.rgb = C_NAVY_DARKER
        mbox.line.color.rgb = C_GOLD_AMBER
        mbox.line.width = Pt(1)

        tmf = mbox.text_frame
        tmf.word_wrap = True
        tmf.margin_left = tmf.margin_right = Inches(0.1)
        tmf.margin_top = Inches(0.06)
        pm1 = tmf.paragraphs[0]
        pm1.text = f"✔ {mtitle}"
        pm1.font.name = "Segoe UI"
        pm1.font.size = Pt(8.5)
        pm1.font.bold = True
        pm1.font.color.rgb = C_WHITE

        pm2 = tmf.add_paragraph()
        pm2.text = msub
        pm2.font.name = "Segoe UI"
        pm2.font.size = Pt(7.5)
        pm2.font.color.rgb = C_CREAM
        pm2.space_before = Pt(1)

    out_pptx = os.path.join(BASE_DIR, "Laporan-Bulanan-Magang-Periode-3.pptx")
    prs.save(out_pptx)
    print("Regenerated polished brand PPTX successfully:", out_pptx)

if __name__ == "__main__":
    generate_deck()
