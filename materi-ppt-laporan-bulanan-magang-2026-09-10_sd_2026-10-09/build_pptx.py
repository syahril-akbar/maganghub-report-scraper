#!/usr/bin/env python3
"""
build_pptx.py
Generate professional 16:9 PowerPoint presentation for:
Laporan Bulanan Magang Periode 2 (10 September – 09 Oktober 2026)
Balai Pengembangan Kompetensi PU Wilayah VIII Makassar
Theme: White Base (#FFFFFF), Brand Navy (#0B3D91), Yellow-Amber Accent (#F59E0B)
"""

import os
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# --- COLOR PALETTE ---
# White Base
BG_WHITE = RGBColor(255, 255, 255)
SURFACE_WHITE = RGBColor(255, 255, 255)
SURFACE_LIGHT = RGBColor(248, 250, 252) # Slate-50

# Brand Navy
NAVY_PRIMARY = RGBColor(11, 61, 145)    # #0B3D91 PUPR Navy
NAVY_DARK = RGBColor(10, 46, 107)       # #0A2E6B Deep Navy
NAVY_LIGHT = RGBColor(238, 242, 255)    # Indigo/Navy 50 for subtle tags

# Yellow / Amber Accent
AMBER_ACCENT = RGBColor(245, 158, 11)   # #F59E0B PUPR Yellow-Amber
AMBER_LIGHT = RGBColor(254, 243, 199)   # Amber-100
AMBER_DARK = RGBColor(180, 83, 9)       # Amber-700

# Slate Text & Borders
TEXT_DARK = RGBColor(30, 41, 59)        # Slate-800
TEXT_MUTED = RGBColor(100, 116, 139)    # Slate-500
BORDER_LIGHT = RGBColor(226, 232, 240)  # Slate-200
BORDER_STRONG = RGBColor(203, 213, 225) # Slate-300
BORDER_NAVY = RGBColor(11, 61, 145)

FONT_HEADING = "Segoe UI"
FONT_BODY = "Segoe UI"

def set_slide_background(slide):
    """Set pure white background for slide."""
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5)
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_WHITE
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, category_tag, title_text, subtitle_text):
    """Add standard modern institutional header."""
    # Top Category Badge (Amber Accent)
    tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.3))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = category_tag.upper()
    p_tag.font.name = FONT_HEADING
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = AMBER_ACCENT

    # Main Slide Title (Navy Primary)
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.733), Inches(0.45))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = FONT_HEADING
    p_title.font.size = Pt(19)
    p_title.font.bold = True
    p_title.font.color.rgb = NAVY_PRIMARY

    # Subtitle Context (Muted Slate)
    sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.12), Inches(11.733), Inches(0.28))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.name = FONT_BODY
    p_sub.font.size = Pt(10.5)
    p_sub.font.color.rgb = TEXT_MUTED

    # Header Divider Accent Bar
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.42), Inches(11.733), Inches(0.02)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER_LIGHT
    line.line.fill.background()

    # Small Yellow Accent Mark on the divider
    accent_mark = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.41), Inches(1.8), Inches(0.04)
    )
    accent_mark.fill.solid()
    accent_mark.fill.fore_color.rgb = AMBER_ACCENT
    accent_mark.line.fill.background()

def add_footer(slide, slide_num, total_slides=6):
    """Add clean institutional footer."""
    # Footer line
    f_line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.015)
    )
    f_line.fill.solid()
    f_line.fill.fore_color.rgb = BORDER_LIGHT
    f_line.line.fill.background()

    # Footer Left
    left_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(9.0), Inches(0.3))
    tf_left = left_box.text_frame
    tf_left.margin_left = tf_left.margin_top = tf_left.margin_right = tf_left.margin_bottom = 0
    p_left = tf_left.paragraphs[0]
    p_left.text = "Bapekom PU Wilayah VIII Makassar • Laporan Bulanan Magang Periode 2 (10 Sep – 09 Okt 2026)"
    p_left.font.name = FONT_BODY
    p_left.font.size = Pt(9)
    p_left.font.color.rgb = TEXT_MUTED

    # Footer Right (Slide Number)
    right_box = slide.shapes.add_textbox(Inches(10.5), Inches(7.1), Inches(2.033), Inches(0.3))
    tf_right = right_box.text_frame
    tf_right.margin_left = tf_right.margin_top = tf_right.margin_right = tf_right.margin_bottom = 0
    p_right = tf_right.paragraphs[0]
    p_right.alignment = PP_ALIGN.RIGHT
    p_right.text = f"Slide {slide_num} / {total_slides}"
    p_right.font.name = FONT_HEADING
    p_right.font.size = Pt(9.5)
    p_right.font.bold = True
    p_right.font.color.rgb = NAVY_PRIMARY

def add_contained_image(slide, img_path, left, top, width, height, caption=None, pad_ratio=0.03):
    """
    Embed image maintaining perfect aspect ratio without stretching/squishing.
    Adds a clean rounded container with subtle border.
    """
    # Container Card
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    card.fill.solid()
    card.fill.fore_color.rgb = SURFACE_WHITE
    card.line.color.rgb = BORDER_STRONG
    card.line.width = Pt(1)

    caption_h = Inches(0.38) if caption else Inches(0)
    avail_w = width - (width * pad_ratio * 2)
    avail_h = height - caption_h - (height * pad_ratio * 2)

    if os.path.exists(img_path):
        try:
            im = Image.open(img_path)
            im_w, im_h = im.size
            scale = min(avail_w / Inches(im_w / 96), avail_h / Inches(im_h / 96))
            dest_w = Inches(im_w / 96) * scale
            dest_h = Inches(im_h / 96) * scale

            dest_left = left + (width - dest_w) / 2
            dest_top = top + Inches(0.04) + (avail_h - dest_h) / 2

            slide.shapes.add_picture(img_path, dest_left, dest_top, dest_w, dest_h)
        except Exception as e:
            print(f"Warning: could not process image {img_path}: {e}")

    # Caption if provided
    if caption:
        cap_box = slide.shapes.add_textbox(
            left + Inches(0.08), top + height - caption_h, width - Inches(0.16), caption_h
        )
        tf_cap = cap_box.text_frame
        tf_cap.word_wrap = True
        tf_cap.margin_left = tf_cap.margin_top = tf_cap.margin_right = tf_cap.margin_bottom = 0
        p_cap = tf_cap.paragraphs[0]
        p_cap.alignment = PP_ALIGN.CENTER
        p_cap.text = caption
        p_cap.font.name = FONT_BODY
        p_cap.font.size = Pt(8)
        p_cap.font.color.rgb = TEXT_MUTED

def add_showcase_header(slide, left, top, width, title_text):
    """Add styled header badge for visual showcase container."""
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.14), top + Inches(0.1), width, Inches(0.28)
    )
    badge.fill.solid()
    badge.fill.fore_color.rgb = NAVY_LIGHT
    badge.line.color.rgb = BORDER_STRONG
    badge.line.width = Pt(0.75)

    tf = badge.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    p.text = title_text
    p.font.name = FONT_HEADING
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = NAVY_PRIMARY

def set_notes(slide, notes_text):
    """Set verbatim speech script in PowerPoint speaker notes."""
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text


# ==========================================
# SLIDE BUILDERS
# ==========================================

def build_slide_1(prs, base_dir):
    """Slide 1: Cover / Sampul."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)

    # Hero Card Container
    hero_left = Inches(0.8)
    hero_top = Inches(0.7)
    hero_w = Inches(11.733)
    hero_h = Inches(6.1)

    hero = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, hero_left, hero_top, hero_w, hero_h)
    hero.fill.solid()
    hero.fill.fore_color.rgb = SURFACE_WHITE
    hero.line.color.rgb = BORDER_STRONG
    hero.line.width = Pt(1.5)

    # Top Brand Dual Stripe (Navy + Amber)
    stripe_navy = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, hero_left, hero_top, hero_w, Inches(0.18))
    stripe_navy.fill.solid()
    stripe_navy.fill.fore_color.rgb = NAVY_PRIMARY
    stripe_navy.line.fill.background()

    stripe_amber = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, hero_left, hero_top, Inches(3.2), Inches(0.18))
    stripe_amber.fill.solid()
    stripe_amber.fill.fore_color.rgb = AMBER_ACCENT
    stripe_amber.line.fill.background()

    # Category Pill
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.2), Inches(3.6), Inches(0.38))
    pill.fill.solid()
    pill.fill.fore_color.rgb = AMBER_ACCENT
    pill.line.fill.background()
    p_tf = pill.text_frame
    p_tf.margin_top = p_tf.margin_bottom = 0
    p_p = p_tf.paragraphs[0]
    p_p.alignment = PP_ALIGN.CENTER
    p_p.text = "LAPORAN BULANAN MAGANG — PERIODE 2"
    p_p.font.name = FONT_HEADING
    p_p.font.size = Pt(10.5)
    p_p.font.bold = True
    p_p.font.color.rgb = RGBColor(255, 255, 255)

    # Main Title
    title_box = slide.shapes.add_textbox(Inches(1.2), Inches(1.75), Inches(10.9), Inches(1.2))
    t_tf = title_box.text_frame
    t_tf.word_wrap = True
    t_tf.margin_left = t_tf.margin_top = t_tf.margin_right = t_tf.margin_bottom = 0
    t_p = t_tf.paragraphs[0]
    t_p.text = "Pengembangan Fitur CMS &\nSistem Informasi Publik SiDAENG"
    t_p.font.name = FONT_HEADING
    t_p.font.size = Pt(30)
    t_p.font.bold = True
    t_p.font.color.rgb = NAVY_PRIMARY

    # Institution & Ministry
    inst_box = slide.shapes.add_textbox(Inches(1.2), Inches(3.1), Inches(10.9), Inches(0.8))
    i_tf = inst_box.text_frame
    i_tf.word_wrap = True
    i_tf.margin_left = i_tf.margin_top = i_tf.margin_right = i_tf.margin_bottom = 0
    i_p1 = i_tf.paragraphs[0]
    i_p1.text = "Balai Pengembangan Kompetensi PU Wilayah VIII Makassar"
    i_p1.font.name = FONT_HEADING
    i_p1.font.size = Pt(16)
    i_p1.font.bold = True
    i_p1.font.color.rgb = TEXT_DARK

    i_p2 = i_tf.add_paragraph()
    i_p2.text = "Badan Pengembangan Sumber Daya Manusia • Kementerian Pekerjaan Umum"
    i_p2.font.name = FONT_BODY
    i_p2.font.size = Pt(13)
    i_p2.font.color.rgb = TEXT_MUTED

    # Divider Line inside Hero Card
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(4.0), Inches(10.9), Inches(0.02))
    div.fill.solid()
    div.fill.fore_color.rgb = BORDER_LIGHT
    div.line.fill.background()

    # 3 Metadata Cards (Side by side)
    cards_data = [
        ("PERIODE PENUGASAN", "10 September – 09 Oktober 2026", "Bulan ke-2 dari 6 Bulan Magang"),
        ("UNIT PENUGASAN", "Subbagian Umum & Tata Usaha", "Tim Pengelola IT & SIM Balai"),
        ("DISUSUN OLEH", "Syahril Akbar", "Peserta Program Magang Nasional")
    ]
    card_w = Inches(3.45)
    card_h = Inches(1.65)
    card_gap = Inches(0.28)

    for idx, (label, val, sub) in enumerate(cards_data):
        c_left = Inches(1.2) + idx * (card_w + card_gap)
        c_top = Inches(4.35)
        c_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left, c_top, card_w, card_h)
        c_shape.fill.solid()
        c_shape.fill.fore_color.rgb = SURFACE_LIGHT
        c_shape.line.color.rgb = BORDER_LIGHT
        c_shape.line.width = Pt(1)

        # Content inside mini card (vertically balanced)
        c_box = slide.shapes.add_textbox(c_left + Inches(0.25), c_top + Inches(0.22), card_w - Inches(0.5), card_h - Inches(0.44))
        c_tf = c_box.text_frame
        c_tf.word_wrap = True
        c_tf.margin_left = c_tf.margin_top = c_tf.margin_right = c_tf.margin_bottom = 0

        p1 = c_tf.paragraphs[0]
        p1.text = label
        p1.font.name = FONT_HEADING
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = AMBER_ACCENT

        p2 = c_tf.add_paragraph()
        p2.text = val
        p2.font.name = FONT_HEADING
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = NAVY_PRIMARY
        p2.space_before = Pt(4)

        p3 = c_tf.add_paragraph()
        p3.text = sub
        p3.font.name = FONT_BODY
        p3.font.size = Pt(9.5)
        p3.font.color.rgb = TEXT_MUTED
        p3.space_before = Pt(2)

    # Institutional bottom badge
    foot_text = slide.shapes.add_textbox(Inches(1.2), Inches(6.35), Inches(10.9), Inches(0.3))
    f_tf = foot_text.text_frame
    f_tf.margin_left = f_tf.margin_top = f_tf.margin_right = f_tf.margin_bottom = 0
    f_p = f_tf.paragraphs[0]
    f_p.text = "Kementerian Pekerjaan Umum • Sigap Membangun Negeri • SDM Terkemuka Indonesia Maju"
    f_p.font.name = FONT_BODY
    f_p.font.size = Pt(9.5)
    f_p.font.color.rgb = TEXT_MUTED

    notes_text = (
        "Selamat pagi Bapak, Ibu, dan teman-teman sekalian yang saya hormati. Terima kasih atas waktu, arahan, dan "
        "kesempatan yang kembali diberikan kepada saya hari ini.\n\n"
        "Pada kesempatan kali ini, saya akan memaparkan Laporan Bulanan Magang Periode ke-2 untuk rentang waktu "
        "10 September hingga 09 Oktober 2026 di Balai Pengembangan Kompetensi PU Wilayah VIII Makassar.\n\n"
        "Jika pada laporan bulan pertama sebelumnya kita berfokus pada tahapan inisiasi, kajian kebutuhan, serta penyusunan "
        "purwarupa antarmuka, maka pada periode kedua ini seluruh fokus penugasan telah masuk ke tahap realisasi konkret. "
        "Saya telah membangun, menyempurnakan, dan menguji modul-modul utama pada Content Management System atau CMS portal SiDAENG—mulai "
        "dari pengelolaan publikasi kegiatan yang terintegrasi media sosial, media informasi digital signage lobi, direktori "
        "tautan kegiatan terpadu—hingga penugasan khusus strategis dalam penguatan infrastruktur server serta dukungan ekosistem digital kedinasan Balai.\n\n"
        "Mari kita masuk ke slide berikutnya untuk melihat gerbang autentikasi, dashboard pusat kendali, serta tata kelola peran pengguna (RBAC) pada CMS SiDAENG."
    )
    set_notes(slide, notes_text)

def build_slide_2(prs, base_dir):
    """Slide 2: Dashboard Utama & RBAC."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    add_header(slide, "MODUL PUSAT KENDALI & KEAMANAN SISTEM", "Dashboard Utama & Tata Kelola Hak Akses Pengguna (RBAC)", "Pusat Kendali, Autentikasi Terpadu, dan Hirarki Peran Kedinasan (/admin & /login)")
    add_footer(slide, 2)

    # LEFT COLUMN (Width: 6.8")
    col_left = Inches(0.8)
    col_top = Inches(1.58)
    col_w = Inches(6.8)

    # Card 1: Pintu Masuk & Pusat Kendali
    card1_h = Inches(1.85)
    c1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, col_top, col_w, card1_h)
    c1.fill.solid()
    c1.fill.fore_color.rgb = SURFACE_WHITE
    c1.line.color.rgb = BORDER_STRONG
    c1.line.width = Pt(1)

    c1_box = slide.shapes.add_textbox(col_left + Inches(0.2), col_top + Inches(0.12), col_w - Inches(0.4), card1_h - Inches(0.24))
    tf1 = c1_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p_c1_t = tf1.paragraphs[0]
    p_c1_t.text = "1. Pintu Masuk Terpadu (/login) & Pusat Kendali (/admin)"
    p_c1_t.font.name = FONT_HEADING
    p_c1_t.font.size = Pt(11.5)
    p_c1_t.font.bold = True
    p_c1_t.font.color.rgb = NAVY_PRIMARY

    bullets1 = [
        ("Gerbang Autentikasi Tunggal: ", "Desain split-screen resmi PU, cookie terenkripsi (SESSION_SECURE_COOKIE), CSRF token, dan rate-limiting throttling anti brute-force."),
        ("Dashboard Operasional: ", "Penyajian seketika metrik harian (warta draf vs terbit, dokumen, agenda diklat, galeri, status linktree aktif)."),
        ("Topbar & Navigasi 4 Kluster: ", "Pencarian cepat Ctrl+K, toggle dark/light, serta sidebar terstruktur: Konten, Struktur & Interaksi, Portal, dan Sistem.")
    ]
    for b_label, b_val in bullets1:
        p = tf1.add_paragraph()
        p.space_before = Pt(3)
        run_lbl = p.add_run()
        run_lbl.text = "• " + b_label
        run_lbl.font.name = FONT_BODY
        run_lbl.font.size = Pt(9.5)
        run_lbl.font.bold = True
        run_lbl.font.color.rgb = TEXT_DARK

        run_val = p.add_run()
        run_val.text = b_val
        run_val.font.name = FONT_BODY
        run_val.font.size = Pt(9.2)
        run_val.font.color.rgb = TEXT_MUTED

    # Card 2: RBAC Architecture & Table
    card2_top = col_top + card1_h + Inches(0.14)
    card2_h = Inches(3.35)
    c2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, card2_top, col_w, card2_h)
    c2.fill.solid()
    c2.fill.fore_color.rgb = SURFACE_WHITE
    c2.line.color.rgb = BORDER_STRONG
    c2.line.width = Pt(1)

    c2_box = slide.shapes.add_textbox(col_left + Inches(0.2), card2_top + Inches(0.12), col_w - Inches(0.4), Inches(0.6))
    tf2 = c2_box.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0

    p_c2_t = tf2.paragraphs[0]
    p_c2_t.text = "2. Arsitektur Matriks Hak Akses Berjenjang (RBAC)"
    p_c2_t.font.name = FONT_HEADING
    p_c2_t.font.size = Pt(11.5)
    p_c2_t.font.bold = True
    p_c2_t.font.color.rgb = NAVY_PRIMARY

    p_c2_s = tf2.add_paragraph()
    p_c2_s.text = "Integrasi Spatie Laravel Permission & Policies menjamin integritas data dan akuntabilitas audit:"
    p_c2_s.font.name = FONT_BODY
    p_c2_s.font.size = Pt(9)
    p_c2_s.font.color.rgb = TEXT_MUTED
    p_c2_s.space_before = Pt(2)

    # TABLE: 4 Roles
    tbl_left = col_left + Inches(0.15)
    tbl_top = card2_top + Inches(0.72)
    tbl_w = col_w - Inches(0.3)
    tbl_h = Inches(2.45)

    table_shape = slide.shapes.add_table(5, 3, tbl_left, tbl_top, tbl_w, tbl_h)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(1.8)
    tbl.columns[1].width = Inches(2.3)
    tbl.columns[2].width = Inches(2.4)

    headers = ["Peran (Role)", "Ruang Lingkup Otoritas", "Fitur Eksklusif & Batasan Keamanan"]
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY_PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = FONT_HEADING
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

    roles_data = [
        ("Super Admin (super_admin)", "Tata kelola teknis & konfigurasi global", "Bypass policy, kelola settings, audit log, proteksi anti-lockout"),
        ("Administrator (admin)", "Pengelolaan operasional modul CMS", "Kelola warta, signage, linktree, akun staf (dilarang ubah Super Admin)"),
        ("Editor (editor)", "Kurasi editorial & peninjauan warta", "Validasi & terbitkan artikel/galeri (tanpa akses akun & sistem)"),
        ("Author (author)", "Penyusunan konten & naskah berita", "Input draf warta kegiatan balai dan usulan materi pelatihan")
    ]
    for row_idx, (r_name, r_auth, r_feat) in enumerate(roles_data, start=1):
        for col_idx, text_val in enumerate([r_name, r_auth, r_feat]):
            cell = tbl.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = SURFACE_WHITE if row_idx % 2 == 1 else SURFACE_LIGHT
            p = cell.text_frame.paragraphs[0]
            p.text = text_val
            p.font.name = FONT_BODY
            p.font.size = Pt(8.3)
            p.font.color.rgb = TEXT_DARK if col_idx == 0 else TEXT_MUTED
            if col_idx == 0:
                p.font.bold = True

    # RIGHT COLUMN: 4 Visual Proofs in 2x2 Grid (Width: 4.7")
    r_left = Inches(7.8)
    r_top = Inches(1.58)
    r_w = Inches(4.733)
    r_h = Inches(5.34)

    # Card background for showcase
    r_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, r_left, r_top, r_w, r_h)
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = SURFACE_LIGHT
    r_card.line.color.rgb = BORDER_STRONG
    r_card.line.width = Pt(1)

    # Header badge on showcase card
    add_showcase_header(slide, r_left, r_top, Inches(3.2), "BUKTI VISUAL IMPLEMENTASI RIIL")

    # 4 images: 2x2 layout
    img_w = Inches(2.15)
    img_h = Inches(2.28)
    gap_x = Inches(0.15)
    gap_y = Inches(0.12)
    base_x = r_left + Inches(0.14)
    base_y = r_top + Inches(0.45)

    shots = [
        (os.path.join(base_dir, "screenshots/00-admin-login.png"), "Gerbang /login Terpadu", base_x, base_y),
        (os.path.join(base_dir, "screenshots/01-admin-dashboard.png"), "Dashboard Utama /admin", base_x + img_w + gap_x, base_y),
        (os.path.join(base_dir, "screenshots/01-admin-users-roles-matrix.png"), "Matriks 4 Peran /admin/users", base_x, base_y + img_h + gap_y),
        (os.path.join(base_dir, "screenshots/01-admin-users-create-role-assign.png"), "Form Assign Peran Pengguna", base_x + img_w + gap_x, base_y + img_h + gap_y),
    ]
    for pth, cap, ix, iy in shots:
        add_contained_image(slide, pth, ix, iy, img_w, img_h, caption=cap, pad_ratio=0.04)

    notes_text = (
        "Bapak, Ibu, dan teman-teman sekalian yang saya hormati, pondasi utama dari keamanan dan keandalan tata kelola portal "
        "SiDAENG terletak pada arsitektur autentikasi terpusat dan manajemen hak akses pengguna berbasis peran atau Role-Based Access Control.\n\n"
        "Pada layar pertama, kita dapat menyaksikan Pintu Masuk Terpadu Administrator di rute /login. Halaman ini dirancang menggunakan standar "
        "desain modern Kementerian PU berformat split-screen responsif. Dari sisi rekayasa keamanan, gerbang ini telah dilengkapi proteksi secure cookie, "
        "validasi token CSRF, serta pembatasan laju percobaan akses untuk mencegah ancaman brute-force.\n\n"
        "Setelah kredensial terverifikasi, pengguna diarahkan ke beranda Dashboard Utama. Di sinilah pusat kendali operasional harian berada. Staf pengelola "
        "langsung disajikan kartu statistik realtime—mencakup status postingan feed, berkas dokumen publik, agenda diklat mendatang, galeri foto, hingga status linktree aktif. "
        "Di sisi kiri, sidebar terorganisir rapi dalam empat kluster kerja: Kelompok Konten, Struktur & Interaksi, Portal, serta Kelompok Sistem. Bilah atas atau topbar juga dilengkapi "
        "utilitas cerdas seperti pencarian cepat, toggle mode gelap/terang, dan tombol peninjauan langsung situs publik.\n\n"
        "Hal mendasar yang ingin saya garis bawahi pada periode ini adalah implementasi Matriks Hak Akses Berjenjang pada modul Manajemen Pengguna. Sistem ini membagi wewenang "
        "ke dalam empat peran kedinasan yang sangat terukur:\n"
        "Pertama, Super Admin, memegang otoritas penuh atas konfigurasi teknis sistem, log audit, dan pengaturan global, dengan mekanisme pengamanan anti-lockout sehingga akun ini kebal dari penghapusan.\n"
        "Kedua, Administrator, bertindak sebagai pengelola operasional seluruh modul konten dan staf teknis, namun secara tegas dibatasi oleh policy agar tidak dapat menyentuh atau menghapus akun Super Admin.\n"
        "Ketiga, Editor, bertugas mengurasi naskah artikel, kategori, dan dokumentasi foto sebelum dipublikasikan ke masyarakat.\n"
        "Dan keempat, Author, yaitu staf pembuat draf materi berita kegiatan balai.\n\n"
        "Dengan pembagian peran dan pembatasan wewenang yang rigid ini, keamanan data balai terjamin, integritas alur kerja operasional terjaga, dan akuntabilitas setiap petugas dapat diaudit secara transparan. "
        "Dari fondasi tata kelola yang kokoh ini, perkenankan saya melanjutkan pemaparan ke modul-modul fungsional yang telah saya tuntaskan, dimulai dari pengelolaan artikel postingan dan integrasi feed media sosial."
    )
    set_notes(slide, notes_text)

def build_slide_3(prs, base_dir):
    """Slide 3: Modul Artikel & Feed Instagram."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    add_header(slide, "MODUL PUBLIKASI & INTEGRASI MEDIA SOSIAL", "Modul Publikasi Berita & Feed Gaya Instagram", "Otomasi Alur Publikasi dari Media Sosial ke Portal Resmi (/admin/articles)")
    add_footer(slide, 3)

    # LEFT COLUMN (Width: 6.8")
    col_left = Inches(0.8)
    col_top = Inches(1.58)
    col_w = Inches(6.8)

    # Card 1: Otomasi Penarik Konten
    c1_h = Inches(2.55)
    c1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, col_top, col_w, c1_h)
    c1.fill.solid()
    c1.fill.fore_color.rgb = SURFACE_WHITE
    c1.line.color.rgb = BORDER_STRONG
    c1.line.width = Pt(1)

    c1_box = slide.shapes.add_textbox(col_left + Inches(0.2), col_top + Inches(0.14), col_w - Inches(0.4), c1_h - Inches(0.28))
    tf1 = c1_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p1_t = tf1.paragraphs[0]
    p1_t.text = "1. Manajemen Warta & Penarik Otomatis Instagram"
    p1_t.font.name = FONT_HEADING
    p1_t.font.size = Pt(11.5)
    p1_t.font.bold = True
    p1_t.font.color.rgb = NAVY_PRIMARY

    bullets1 = [
        ("Tabel Manajemen Postingan: ", "Filter cepat status (Terbit/Draf), tab Semua vs Postingan Saya, dan pencarian multi-kolom instan (judul, cuplikan, lokasi, slug)."),
        ("Instagram Scraper Engine: ", "Staf cukup menempelkan URL postingan feed/reels Instagram resmi Balai ke kolom input."),
        ("Ekstraksi Mandiri & Cepat: ", "Tombol 'Tarik Otomatis' mengunduh foto berseri (carousel), video, tanggal, dan narasi lengkap tanpa entri manual."),
        ("Verifikasi Kesiapan Tools: ", "Dilengkapi tombol pemeriksa status keandalan tools scraper backend.")
    ]
    for b_lbl, b_val in bullets1:
        p = tf1.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # Card 2: Standarisasi Visual & Live Preview
    c2_top = col_top + c1_h + Inches(0.14)
    c2_h = Inches(2.65)
    c2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, c2_top, col_w, c2_h)
    c2.fill.solid()
    c2.fill.fore_color.rgb = SURFACE_WHITE
    c2.line.color.rgb = BORDER_STRONG
    c2.line.width = Pt(1)

    c2_box = slide.shapes.add_textbox(col_left + Inches(0.2), c2_top + Inches(0.14), col_w - Inches(0.4), c2_h - Inches(0.28))
    tf2 = c2_box.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0

    p2_t = tf2.paragraphs[0]
    p2_t.text = "2. Standarisasi Aspek Rasio, Editor & Live Phone Preview"
    p2_t.font.name = FONT_HEADING
    p2_t.font.size = Pt(11.5)
    p2_t.font.bold = True
    p2_t.font.color.rgb = NAVY_PRIMARY

    bullets2 = [
        ("4 Format Rasio Aspek: ", "Pilihan 4:5 Feed Potret, 9:16 Reels Vertikal, 1:1 Persegi, dan 16:9 Lanskap."),
        ("Cropper Canvas Modal: ", "Kendali rotasi, zoom, geser, dan kunci rasio agar materi visual tidak terpotong saat terbit."),
        ("Rekomendasi Tagar PU: ", "Tombol pintas tagar resmi (#Bapekom8, #KemenPU), penetapan lokasi, dan opsi Pin Headline beranda."),
        ("Live Smartphone Preview: ", "Simulasi layar ponsel di formulir admin dengan toggle Fit Utuh vs Cover untuk presisi tampilan.")
    ]
    for b_lbl, b_val in bullets2:
        p = tf2.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # RIGHT COLUMN: 3 Evidence Screenshots (Width: 4.733")
    r_left = Inches(7.8)
    r_top = Inches(1.58)
    r_w = Inches(4.733)
    r_h = Inches(5.34)

    r_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, r_left, r_top, r_w, r_h)
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = SURFACE_LIGHT
    r_card.line.color.rgb = BORDER_STRONG
    r_card.line.width = Pt(1)

    # Header badge on showcase card
    add_showcase_header(slide, r_left, r_top, Inches(3.6), "BUKTI VISUAL SUB-FITUR ARTIKEL & FEED")

    # 3 Images stacked
    img_h = Inches(1.52)
    gap_y = Inches(0.1)
    base_x = r_left + Inches(0.14)
    base_w = r_w - Inches(0.28)
    base_y = r_top + Inches(0.42)

    shots = [
        (os.path.join(base_dir, "screenshots/02-admin-articles-list.png"), "Sub-Fitur 1: Tabel Manajemen & Filter Postingan", base_y),
        (os.path.join(base_dir, "screenshots/03-admin-articles-create-form.png"), "Sub-Fitur 2 & 3: Form Penarik IG & Phone Preview", base_y + img_h + gap_y),
        (os.path.join(base_dir, "screenshots/feed-instagram-public.png"), "Sub-Fitur 4: Tampilan Feed Publik 3-Kolom SiDAENG", base_y + (img_h + gap_y) * 2),
    ]
    for pth, cap, iy in shots:
        add_contained_image(slide, pth, base_x, iy, base_w, img_h, caption=cap, pad_ratio=0.03)

    notes_text = (
        "Bapak, Ibu, dan teman-teman sekalian yang saya hormati, modul spesifik pertama yang saya kembangkan secara mendalam adalah pengelolaan "
        "publikasi warta dan kegiatan kedinasan melalui menu admin articles.\n\n"
        "Dalam operasional kehumasan balai, kendala yang sering terjadi adalah lambatnya pembaruan berita di website resmi karena staf harus memindahkan "
        "konten satu per satu dari media sosial ke CMS. Untuk mengatasi kendala ini, saya merancang dan mengimplementasikan serangkaian sub-fitur otomasi yang saling terintegrasi:\n\n"
        "Sub-fitur pertama adalah Tabel Manajemen Postingan dengan sistem pencarian dan filter cepat berdasarkan status terbit, draf, maupun kategori kegiatan. Di sini petugas dapat memantau seluruh artikel balai secara terorganisir.\n\n"
        "Sub-fitur kedua adalah Mesin Penarik Otomatis Instagram. Pengelola hanya perlu menempelkan satu tautan URL postingan feed atau reels Instagram resmi Balai ke dalam kolom yang tersedia, lalu menekan tombol Tarik Otomatis. Sistem secara mandiri akan mengunduh seluruh album foto carousel, media video, narasi kegiatan, tanggal rilis, hingga lokasi kegiatan dalam hitungan detik.\n\n"
        "Sub-fitur ketiga adalah Format Aspek Rasio dan Pemotong Gambar Terpadu. Kami menyediakan empat standar rasio tampilan: 4 banding 5 untuk feed potret, 9 banding 16 untuk reels vertikal, 1 banding 1 untuk persegi, dan 16 banding 9 untuk layar lebar, lengkap dengan alat pemotong foto Cropper berbasis peramban agar tidak ada bagian penting infografis yang terpotong.\n\n"
        "Sub-fitur keempat mencakup editor caption yang telah dilengkapi tombol rekomendasi tagar kedinasan Kementerian PU, opsi penetapan draf atau terbit, serta fitur sematan pin prioritas di halaman depan. Dan sub-fitur kelima adalah Live Smartphone Preview di sisi kanan formulir, sehingga staf dapat melihat persis bagaimana postingan tersebut akan tampil di layar ponsel masyarakat bahkan sebelum tombol simpan ditekan.\n\n"
        "Hasil akhirnya dapat kita lihat pada tangkapan layar publik feed 3-kolom di portal SiDAENG yang sangat modern, ringan, dan nyaman diakses oleh seluruh aparatur sipil negara maupun masyarakat umum."
    )
    set_notes(slide, notes_text)

def build_slide_4(prs, base_dir):
    """Slide 4: TV Media Digital Signage."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    add_header(slide, "MODUL DISPLAY INFORMASI PUBLIK LOBI", "Modul TV Media Digital Signage Lobi", "Media Informasi Display Lobi Terpadu (/admin/tv-media & /tv-media)")
    add_footer(slide, 4)

    # LEFT COLUMN (Width: 6.8")
    col_left = Inches(0.8)
    col_top = Inches(1.58)
    col_w = Inches(6.8)

    # Card 1: Layout & Multi-Sumber
    c1_h = Inches(2.55)
    c1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, col_top, col_w, c1_h)
    c1.fill.solid()
    c1.fill.fore_color.rgb = SURFACE_WHITE
    c1.line.color.rgb = BORDER_STRONG
    c1.line.width = Pt(1)

    c1_box = slide.shapes.add_textbox(col_left + Inches(0.2), col_top + Inches(0.14), col_w - Inches(0.4), c1_h - Inches(0.28))
    tf1 = c1_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p1_t = tf1.paragraphs[0]
    p1_t.text = "1. Tata Letak Fleksibel & Multi-Sumber Media"
    p1_t.font.name = FONT_HEADING
    p1_t.font.size = Pt(11.5)
    p1_t.font.bold = True
    p1_t.font.color.rgb = NAVY_PRIMARY

    bullets1 = [
        ("Pilihan Display Mode: ", "Split-Screen (68% video : 32% agenda/warta), Fullscreen Video (100% layar), dan Slide Banner & Infografis otomatis."),
        ("Multi-Sumber Media: ", "Dukungan YouTube (video/playlist/live), Google Drive seamless auto-loop, Live Stream HLS (.m3u8), dan file MP4 lokal."),
        ("Kebijakan Audio Cerdas: ", "Opsi mute bawaan untuk memenuhi browser autoplay security policy."),
        ("Header & Jam Digital WITA: ", "Teks sambutan instansi dan jam digital tersinkronisasi Waktu Indonesia Tengah.")
    ]
    for b_lbl, b_val in bullets1:
        p = tf1.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # Card 2: Otomasi Layar & Ramah Kedinasan
    c2_top = col_top + c1_h + Inches(0.14)
    c2_h = Inches(2.65)
    c2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, c2_top, col_w, c2_h)
    c2.fill.solid()
    c2.fill.fore_color.rgb = SURFACE_WHITE
    c2.line.color.rgb = BORDER_STRONG
    c2.line.width = Pt(1)

    c2_box = slide.shapes.add_textbox(col_left + Inches(0.2), c2_top + Inches(0.14), col_w - Inches(0.4), c2_h - Inches(0.28))
    tf2 = c2_box.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0

    p2_t = tf2.paragraphs[0]
    p2_t.text = "2. Smart Heartbeat, Jadwal Shalat & Hemat Daya"
    p2_t.font.name = FONT_HEADING
    p2_t.font.size = Pt(11.5)
    p2_t.font.bold = True
    p2_t.font.color.rgb = NAVY_PRIMARY

    bullets2 = [
        ("Smart Heartbeat (30 Detik): ", "TV lobi polling berkala ke server; perubahan di admin tayang otomatis tanpa restart peramban atau sentuhan fisik."),
        ("Panel Samping & News Ticker: ", "Rotasi otomatis agenda pelatihan aktif (12 dtk) dan teks berjalan warta di bagian bawah layar."),
        ("Jadwal Shalat Hisab Kemenag: ", "Perhitungan astronomis Kota Makassar (-5.1477, 119.4327) + koreksi ihtiyat (+2 mnt), dengan auto-mute adzan 10 menit."),
        ("Mode Siaga Hemat Daya: ", "Jadwal tayang siaran kantor (07.30 - 17.00 WITA), otomatis beralih ke mode siaga jam di luar jam dinas.")
    ]
    for b_lbl, b_val in bullets2:
        p = tf2.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # RIGHT COLUMN: 3 Evidence Screenshots (Width: 4.733")
    r_left = Inches(7.8)
    r_top = Inches(1.58)
    r_w = Inches(4.733)
    r_h = Inches(5.34)

    r_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, r_left, r_top, r_w, r_h)
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = SURFACE_LIGHT
    r_card.line.color.rgb = BORDER_STRONG
    r_card.line.width = Pt(1)

    # Header badge on showcase card
    add_showcase_header(slide, r_left, r_top, Inches(3.4), "BUKTI VISUAL SUB-FITUR TV MEDIA")

    img_h = Inches(1.52)
    gap_y = Inches(0.1)
    base_x = r_left + Inches(0.14)
    base_w = r_w - Inches(0.28)
    base_y = r_top + Inches(0.42)

    shots = [
        (os.path.join(base_dir, "screenshots/04-admin-tv-media-config.png"), "Sub-Fitur 1 & 2: Konfigurasi Layout & Media", base_y),
        (os.path.join(base_dir, "screenshots/04-admin-tv-media-prayer-schedule.png"), "Sub-Fitur 3 & 4: Jadwal Shalat & Smart Heartbeat", base_y + img_h + gap_y),
        (os.path.join(base_dir, "screenshots/tv-media-public.png"), "Sub-Fitur 5: Tampilan Siaran Live Display Lobi", base_y + (img_h + gap_y) * 2),
    ]
    for pth, cap, iy in shots:
        add_contained_image(slide, pth, base_x, iy, base_w, img_h, caption=cap, pad_ratio=0.03)

    notes_text = (
        "Bapak, Ibu, dan teman-teman sekalian yang saya hormati, inovasi kedua yang saya bangun secara menyeluruh adalah modul TV Media "
        "Digital Signage yang dikhususkan untuk layar monitor informasi publik di lobi dan area tunggu kantor Balai.\n\n"
        "Tantangan utama yang kami selesaikan pada modul ini adalah menghilangkan ketergantungan kantor terhadap software digital signage pihak "
        "ketiga yang berbayar atau rumit dioperasikan. Di dalam panel admin /admin/tv-media, saya membangun sistem konfigurasi yang sangat lengkap dan fleksibel:\n\n"
        "Sub-fitur pertama adalah Pilihan Tata Letak Layar. Admin dapat memilih mode Split-Screen 68 banding 32 yang membagi layar menjadi video utama "
        "dan panel samping warta, atau beralih ke Fullscreen Video 100 persen saat ada pemutaran film dokumenter penting.\n\n"
        "Sub-fitur kedua adalah Multi-Sumber Media dan Audio Policy. Sistem mampu memutar siaran dari YouTube, Google Drive dengan perulangan otomatis tanpa jeda, "
        "siaran langsung streaming HLS m3u8, maupun video MP4 yang diunggah ke server lokal. Fitur mute audio otomatis memastikan pemutaran video langsung berjalan tanpa terblokir oleh kebijakan autoplay peramban.\n\n"
        "Sub-fitur ketiga adalah Panel Samping Agenda dan Teks Berjalan. Admin dapat menampilkan hingga belasan agenda pelatihan terkini dengan rotasi otomatis per 12 detik, "
        "didukung running text di bagian bawah layar yang menggabungkan pesan dinas dan warta website.\n\n"
        "Sub-fitur keempat yang sangat penting secara operasional adalah Smart Heartbeat 30 Detik. Layar TV di lobi secara mandiri memeriksa pembaruan data setiap 30 detik. "
        "Jadi ketika staf humas mengubah video atau teks dari ruang kerjanya, tampilan TV di lobi langsung berganti sendiri tanpa perlu teknisi membawa mouse atau merestart komputer TV.\n\n"
        "Dan sub-fitur kelima adalah Integrasi Jadwal Shalat Digital Presisi Makassar berbasis hisab astronomi Kementerian Agama. Sistem menampilkan pengingat waktu shalat secara akurat "
        "dan membisukan suara video selama 10 menit saat waktu adzan tiba, serta fitur jam kerja hemat daya yang otomatis menonaktifkan video berat di luar jam dinas kantor."
    )
    set_notes(slide, notes_text)

def build_slide_5(prs, base_dir):
    """Slide 5: Direktori Linktree Kegiatan Diklat."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    add_header(slide, "MODUL DIREKTORI TAUTAN TERPADU", "Direktori Linktree Layanan Satu Pintu Diklat Balai", "Transformasi Akses Informasi Pelatihan Terpadu (/admin/linktrees & /link-kegiatan)")
    add_footer(slide, 5)

    # LEFT COLUMN (Width: 6.8")
    col_left = Inches(0.8)
    col_top = Inches(1.58)
    col_w = Inches(6.8)

    # Card 1: Solusi Masalah & Self-Hosted
    c1_h = Inches(2.4)
    c1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, col_top, col_w, c1_h)
    c1.fill.solid()
    c1.fill.fore_color.rgb = SURFACE_WHITE
    c1.line.color.rgb = BORDER_STRONG
    c1.line.width = Pt(1)

    c1_box = slide.shapes.add_textbox(col_left + Inches(0.2), col_top + Inches(0.14), col_w - Inches(0.4), c1_h - Inches(0.28))
    tf1 = c1_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p1_t = tf1.paragraphs[0]
    p1_t.text = "1. Penyelesaian Masalah Lapangan & Kemandirian Digital"
    p1_t.font.name = FONT_HEADING
    p1_t.font.size = Pt(11.5)
    p1_t.font.bold = True
    p1_t.font.color.rgb = NAVY_PRIMARY

    bullets1 = [
        ("Eliminasi Fragmentasi WhatsApp: ", "Tautan registrasi, materi narasumber, Zoom, absensi digital harian, dan evaluasi terpusat satu pintu tanpa tenggelam di grup chat."),
        ("100% Self-Hosted Mandiri: ", "Mengeliminasi ketergantungan pada SaaS berbayar pihak ketiga (Linktree Pro/Bitly) dengan domain resmi instansi sidaengpumakassar.com."),
        ("Manajemen Direktori Terpusat: ", "Kurasi kegiatan kedinasan dengan status terbit/draf, pencarian nama diklat, dan generator slug otomatis."),
        ("Ramah Kode QR: ", "Alamat slug pendek yang sangat mudah dicetak menjadi kode QR pada standing banner pintu masuk kelas pelatihan.")
    ]
    for b_lbl, b_val in bullets1:
        p = tf1.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # Card 2: Dynamic Builder & Presensi Terjadwal
    c2_top = col_top + c1_h + Inches(0.14)
    c2_h = Inches(2.8)
    c2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, c2_top, col_w, c2_h)
    c2.fill.solid()
    c2.fill.fore_color.rgb = SURFACE_WHITE
    c2.line.color.rgb = BORDER_STRONG
    c2.line.width = Pt(1)

    c2_box = slide.shapes.add_textbox(col_left + Inches(0.2), c2_top + Inches(0.14), col_w - Inches(0.4), c2_h - Inches(0.28))
    tf2 = c2_box.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0

    p2_t = tf2.paragraphs[0]
    p2_t.text = "2. Dynamic Component Builder & Smart Auto-Schedule"
    p2_t.font.name = FONT_HEADING
    p2_t.font.size = Pt(11.5)
    p2_t.font.bold = True
    p2_t.font.color.rgb = NAVY_PRIMARY

    bullets2 = [
        ("Identitas Resmi PU: ", "Preset warna Navy PU (#1E3A8A), Amber PU (#D97706), Biru Bahari (#0284C7) yang otomatis diaplikasikan pada tombol dan ring logo."),
        ("Dynamic Block Builder: ", "Kombinasi fleksibel Tombol Tautan (11 pilihan ikon aksi), Pembatas Kategori (Divider), dan Kotak Maklumat Panitia (Notice Block)."),
        ("Penjadwalan Bersyarat Cerdas: ", "Link absensi/evaluasi otomatis berstatus lencana 'Segera Tersedia' dan terkunci sebelum jadwal buka, cegah kecurangan presensi."),
        ("Helpdesk Terpadu: ", "Integrasi kotak narahubung panitia pelatihan ke WhatsApp & email resmi PIC di bagian bawah halaman ponsel peserta.")
    ]
    for b_lbl, b_val in bullets2:
        p = tf2.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_MUTED

    # RIGHT COLUMN: Layout showing 2 Admin Screenshots + 1 Tall Mobile Screenshot!
    r_left = Inches(7.8)
    r_top = Inches(1.58)
    r_w = Inches(4.733)
    r_h = Inches(5.34)

    r_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, r_left, r_top, r_w, r_h)
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = SURFACE_LIGHT
    r_card.line.color.rgb = BORDER_STRONG
    r_card.line.width = Pt(1)

    # Header badge on showcase card
    add_showcase_header(slide, r_left, r_top, Inches(3.6), "BUKTI VISUAL SUB-FITUR LINKTREE DIKLAT")

    # Sub-columns inside right showcase:
    # Left side: 2 admin landscape screenshots (width 2.6", height 2.25" each)
    # Right side: 1 portrait mobile screenshot (width 1.7", height 4.65")
    sub_left_w = Inches(2.65)
    sub_right_w = Inches(1.8)
    sub_gap = Inches(0.12)
    s_x1 = r_left + Inches(0.12)
    s_x2 = s_x1 + sub_left_w + sub_gap
    s_y = r_top + Inches(0.42)

    img_admin_h = Inches(2.3)
    admin_gap_y = Inches(0.12)

    add_contained_image(
        slide, os.path.join(base_dir, "screenshots/05-admin-linktree-list.png"),
        s_x1, s_y, sub_left_w, img_admin_h, caption="Sub-Fitur 1: Panel Direktori Diklat", pad_ratio=0.03
    )
    add_contained_image(
        slide, os.path.join(base_dir, "screenshots/05-admin-linktree-create-builder.png"),
        s_x1, s_y + img_admin_h + admin_gap_y, sub_left_w, img_admin_h, caption="Sub-Fitur 2 & 3: Builder & Preview", pad_ratio=0.03
    )
    add_contained_image(
        slide, os.path.join(base_dir, "screenshots/05-public-linktree-single-pelatihan.png"),
        s_x2, s_y, sub_right_w, Inches(4.72), caption="Sub-Fitur 4 & 5: Output Mobile", pad_ratio=0.03
    )

    notes_text = (
        "Bapak, Ibu, dan teman-teman sekalian yang saya hormati, fitur spesifik ketiga yang saya rancang dan bangun secara penuh adalah "
        "modul Direktori Tautan Kegiatan Terpadu atau Linktree Kedinasan.\n\n"
        "Dalam penyelenggaraan pelatihan teknis di Balai, kita sering mengamati masalah klasik di lapangan: peserta pelatihan sering kali kebingungan "
        "mencari tautan penting karena tautan registrasi, modul materi, link Zoom, presensi harian, dan kuesioner evaluasi tersebar terpisah-pisah di percakapan grup WhatsApp. "
        "Akibatnya, panitia harus melayani pertanyaan berulang setiap hari. Di sisi lain, instansi pemerintah tidak semestinya bergantung pada layanan komersial pihak ketiga seperti Linktree berbayar.\n\n"
        "Untuk menyelesaikan persoalan ini secara tuntas dan mandiri, saya membangun fitur Linktree internal yang terintegrasi langsung di sistem SiDAENG:\n\n"
        "Sub-fitur pertama adalah Manajemen Direktori Pelatihan di panel admin. Setiap kegiatan diklat memiliki slug alamat web singkat dan resmi, yang sangat praktis dicetak "
        "menjadi kode QR pada standing banner pintu masuk kelas maupun disematkan di bio media sosial Balai.\n\n"
        "Sub-fitur kedua adalah Dynamic Component Builder dengan Kustomisasi Identitas PU. Pengelola tidak hanya bisa menambahkan tombol link biasa, tetapi juga dapat menyusun "
        "blok pembatas antar-kategori materi, menambahkan kotak catatan maklumat panitia, memilih dari sebelas ragam ikon penjelas, serta memilih palet warna khas Kementerian Pekerjaan Umum—seperti Navy PU dan Amber PU—yang otomatis diaplikasikan pada tombol dan ring logo instansi.\n\n"
        "Sub-fitur ketiga yang sangat strategis adalah Penjadwalan Bersyarat Cerdas atau Smart Auto-Schedule. Panitia dapat mengatur tanggal dan jam tayang presensi maupun evaluasi. "
        "Seperti yang dapat Bapak/Ibu lihat pada bukti tangkapan layar output nyata di sebelah kanan—yaitu pada Pelatihan Pemeriksaan Kerusakan Bangunan Gedung periode 20 hingga 28 Oktober 2026—tautan "
        "yang belum dibuka secara otomatis diberi lencana 'Segera Tersedia' dan terkunci dari akses peserta. Hal ini menjaga integritas kedisiplinan absensi tanpa membebani panitia untuk mengedit link secara manual di luar jam kerja.\n\n"
        "Dan yang terakhir, di bagian bawah halaman terdapat kotak Informasi dan Narahubung terintegrasi ke WhatsApp dan email PIC panitia. Halaman ini sangat ringan, responsif, "
        "dan hemat kuota internet ketika dibuka di peramban ponsel peserta. Inilah wujud nyata digitalisasi layanan pelatihan yang mandiri, rapi, dan profesional di Balai kita.\n\n"
        "Demikian capaian utama pengembangan modul-modul fungsional portal SiDAENG pada periode ini. Selanjutnya, perkenankan saya melaporkan pelaksanaan penugasan khusus dan kontribusi strategis dalam penguatan infrastruktur server serta dukungan ekosistem digital kedinasan Balai."
    )
    set_notes(slide, notes_text)

def build_slide_6(prs, base_dir):
    """Slide 6: Penugasan Khusus: Infrastruktur Server & Dukungan Ekosistem Digital Balai."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    add_header(slide, "KONTRIBUSI STRATEGIS & PENUGASAN KHUSUS", "Infrastruktur Server & Dukungan Ekosistem Digital Balai", "Penguatan Cloud VPS, Peladen On-Premise, QA Sistem PINISI, dan Sarpras KLOP PU")
    add_footer(slide, 6)

    # TOP SECTION (Height: 2.82")
    # Left Box: 3 Bidang Fokus (Width: 5.9")
    t_left = Inches(0.8)
    t_top = Inches(1.52)
    t_left_w = Inches(5.9)
    t_h = Inches(2.82)

    c_fokus = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, t_left, t_top, t_left_w, t_h)
    c_fokus.fill.solid()
    c_fokus.fill.fore_color.rgb = SURFACE_WHITE
    c_fokus.line.color.rgb = BORDER_STRONG
    c_fokus.line.width = Pt(1)

    cf_box = slide.shapes.add_textbox(t_left + Inches(0.18), t_top + Inches(0.12), t_left_w - Inches(0.36), t_h - Inches(0.24))
    tf_fokus = cf_box.text_frame
    tf_fokus.word_wrap = True
    tf_fokus.margin_left = tf_fokus.margin_top = tf_fokus.margin_right = tf_fokus.margin_bottom = 0

    p_f_t = tf_fokus.paragraphs[0]
    p_f_t.text = "Tiga Bidang Fokus Penugasan Khusus Balai"
    p_f_t.font.name = FONT_HEADING
    p_f_t.font.size = Pt(11)
    p_f_t.font.bold = True
    p_f_t.font.color.rgb = NAVY_PRIMARY

    fokus_bullets = [
        ("1. Infrastruktur Server & Isolasi Beban: ", "Pengadaan 2 Cloud VPS Domainesia (PINISI & SiArsip: 2 Core vCPU, 2GB RAM, 30GB SSD, Ubuntu LTS, aaPanel), isolasi beban dari server SiDAENG cegah OOM & SPOF, deployment PAJOKKA (pajokka.sidaengpumakassar.com), & instalasi aaPanel PC server cadangan."),
        ("2. Pengawalan Teknis & QA PINISI: ", "Pendampingan on-site seksi penyelenggara, troubleshooting langsung, observasi lapangan & evaluasi QA fitur, serta tim IT & demonstrator soft launching."),
        ("3. Dukungan Sarpras Siaran KLOP PU: ", "Sub-operator navigator visual materi presentasi Talkshow SPAM Mamminasata Mengalir & instalasi sarpras studio podcast edukasi.")
    ]
    for b_lbl, b_val in fokus_bullets:
        p = tf_fokus.add_paragraph()
        p.space_before = Pt(3.5)
        r1 = p.add_run()
        r1.text = "• " + b_lbl
        r1.font.name = FONT_BODY
        r1.font.size = Pt(9)
        r1.font.bold = True
        r1.font.color.rgb = TEXT_DARK
        r2 = p.add_run()
        r2.text = b_val
        r2.font.name = FONT_BODY
        r2.font.size = Pt(8.6)
        r2.font.color.rgb = TEXT_MUTED

    # Top Right Box: Table Matriks (Width: 5.65", Height: 2.82")
    t_right_x = t_left + t_left_w + Inches(0.18)
    t_right_w = Inches(5.65)

    c_matriks = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, t_right_x, t_top, t_right_w, t_h)
    c_matriks.fill.solid()
    c_matriks.fill.fore_color.rgb = SURFACE_WHITE
    c_matriks.line.color.rgb = BORDER_STRONG
    c_matriks.line.width = Pt(1)

    cm_box = slide.shapes.add_textbox(t_right_x + Inches(0.18), t_top + Inches(0.12), t_right_w - Inches(0.36), Inches(0.28))
    tf_mat = cm_box.text_frame
    tf_mat.margin_left = tf_mat.margin_top = tf_mat.margin_right = tf_mat.margin_bottom = 0
    p_m_t = tf_mat.paragraphs[0]
    p_m_t.text = "Matriks Rekapitulasi Penugasan & Output Nyata"
    p_m_t.font.name = FONT_HEADING
    p_m_t.font.size = Pt(11)
    p_m_t.font.bold = True
    p_m_t.font.color.rgb = NAVY_PRIMARY

    # 5-Row Matriks Table
    tbl_left = t_right_x + Inches(0.10)
    tbl_top = t_top + Inches(0.38)
    tbl_w = t_right_w - Inches(0.20)
    tbl_h = Inches(2.32)

    table_shape = slide.shapes.add_table(6, 4, tbl_left, tbl_top, tbl_w, tbl_h)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(1.3)
    tbl.columns[1].width = Inches(1.3)
    tbl.columns[2].width = Inches(1.4)
    tbl.columns[3].width = Inches(1.45)

    m_headers = ["Bidang Fokus", "Lingkup / Sistem", "Uraian Teknis", "Output Nyata bagi Balai"]
    for i, h in enumerate(m_headers):
        cell = tbl.cell(0, i)
        cell.margin_top = Pt(3)
        cell.margin_bottom = Pt(3)
        cell.margin_left = Pt(4)
        cell.margin_right = Pt(4)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY_PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = FONT_HEADING
        p.font.size = Pt(8.2)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

    matrix_rows = [
        ("Infrastruktur Cloud", "VPS PINISI & SiArsip", "Pengadaan 2 VPS (2 Core, 2GB, 30GB), aaPanel", "Komputasi mandiri terisolasi dari beban web SiDAENG"),
        ("Deployment Subdomain", "Aplikasi PAJOKKA", "Vhost Nginx, PHP 8.4, SSL, deploy web", "Layanan PAJOKKA aktif & stabil diakses publik"),
        ("Infrastruktur On-Premise", "PC Server Cadangan", "Instalasi aaPanel PC server cadangan balai", "Kesiapan disaster recovery & staging internal"),
        ("Sistem Informasi Diklat", "PINISI Bapekom VIII", "Pendampingan on-site penyelenggara, QA, demo", "Mitigasi kendala lapangan & peningkatan mutu (QA)"),
        ("Operasional Event", "Platform KLOP PU", "Navigator materi Talkshow & sarpras podcast", "Kelancaran siaran langsung kedinasan air minum")
    ]
    for row_idx, (c0, c1, c2, c3) in enumerate(matrix_rows, start=1):
        for col_idx, text_val in enumerate([c0, c1, c2, c3]):
            cell = tbl.cell(row_idx, col_idx)
            cell.margin_top = Pt(2.5)
            cell.margin_bottom = Pt(2.5)
            cell.margin_left = Pt(4)
            cell.margin_right = Pt(4)
            cell.fill.solid()
            cell.fill.fore_color.rgb = SURFACE_WHITE if row_idx % 2 == 1 else SURFACE_LIGHT
            p = cell.text_frame.paragraphs[0]
            p.text = text_val
            p.font.name = FONT_BODY
            p.font.size = Pt(7.4)
            p.font.color.rgb = TEXT_DARK if col_idx == 0 else TEXT_MUTED
            if col_idx == 0:
                p.font.bold = True

    # BOTTOM SECTION: 3 Documentation Slots Side-by-Side (Height: 2.50")
    b_top = t_top + t_h + Inches(0.12)
    b_h = Inches(2.50)
    b_card_w = Inches(3.78)
    b_gap = Inches(0.19)

    doc_slots = [
        (os.path.join(base_dir, "screenshots/06-aapanel-cloud-vps.png"), "Slot 1: Cloud VPS PINISI & SiArsip (aaPanel LEMP Stack)"),
        (os.path.join(base_dir, "screenshots/06-aapanel-server-cadangan-lokal.png"), "Slot 2: PC Server Cadangan Linux On-Premise Balai"),
        (os.path.join(base_dir, "screenshots/06-ruang-server-dan-jaringan-fisik.png"), "Slot 3: Ruang Server & Dukungan Operasional Balai")
    ]
    for idx, (img_path, cap) in enumerate(doc_slots):
        x_pos = Inches(0.8) + idx * (b_card_w + b_gap)
        add_contained_image(slide, img_path, x_pos, b_top, b_card_w, b_h, caption=cap, pad_ratio=0.03)

    notes_text = (
        "Bapak, Ibu, dan teman-teman sekalian yang saya hormati, sebagai penutup pemaparan laporan kemajuan magang periode kedua ini, "
        "perkenankan saya menyampaikan penugasan khusus dan kontribusi strategis yang saya laksanakan untuk mendukung kelancaran ekosistem "
        "teknologi informasi dan operasional di Balai Pengembangan Kompetensi PU Wilayah VIII Makassar.\n\n"
        "Penugasan ini mencakup tiga bidang fokus utama: pertama penguatan infrastruktur komputasi server, kedua pendampingan teknis sistem informasi "
        "kedinasan, dan ketiga dukungan operasional sarana siaran kedinasan.\n\n"
        "Bidang fokus pertama adalah infrastruktur server. Untuk menjamin keandalan sistem PINISI dan SiArsip, saya menyiapkan dua unit Cloud VPS "
        "mandiri dengan spesifikasi masing-masing 2 Core vCPU, RAM 2 Gigabyte, dan penyimpanan 30 Gigabyte SSD berbasis Linux Ubuntu Server dan control panel aaPanel. "
        "Mengapa kedua sistem ini tidak digabung ke dalam server portal SiDAENG? Pertimbangan utamanya adalah kapasitas dan keandalan. Server SiDAENG saat ini difokuskan "
        "untuk menangani trafik web portal utama, tayangan streaming TV digital signage, dan tautan kegiatan. Kapasitas perangkat kerasnya belum memadai untuk menampung "
        "multi-aplikasi monolitik sekaligus. Jika dipaksakan bergabung, risiko perebutan sumber daya memori dan crash akibat kehabisan memori (Out-Of-Memory) sangat besar. "
        "Dengan isolasi beban kerja pada Cloud VPS mandiri, kita mengeliminasi Single Point of Failure sehingga stabilitas seluruh sistem terjamin.\n"
        "Selain penyiapan Cloud VPS, pada server SiDAENG saya juga melakukan konfigurasi virtual host dan mendeploy aplikasi web PAJOKKA pada subdomain resmi pajokka.sidaengpumakassar.com "
        "dengan lingkungan PHP 8.4 dan proteksi SSL. Di ranah peladen on-premise kantor Balai, saya juga menginstalasi kontrol panel aaPanel pada PC server cadangan di ruang server "
        "untuk memfasilitasi pencadangan data lokal dan lingkungan staging internal.\n\n"
        "Bidang fokus kedua adalah pengawalan teknis sistem informasi Balai. Pada sistem PINISI, peran saya tidak hanya di balik meja; saya sering terjun langsung mendatangi "
        "rekan-rekan seksi penyelenggara pelatihan untuk mendampingi penggunaan sistem secara langsung dan menyelesaikan kendala teknis saat itu juga (troubleshooting on-site). "
        "Saya mengamati bagaimana sistem ini diterapkan secara nyata di lapangan oleh penyelenggara, lalu mencatat seluruh evaluasi apabila ditemukan alur atau fitur yang belum sesuai "
        "dengan kebutuhan kerja lapangan, yang kami dokumentasikan sebagai fungsi Quality Assurance (QA) demi penyempurnaan sistem yang berkelanjutan. Selain itu, saya juga dipercaya "
        "bertindak sebagai tim IT dan operator demonstrator alur fitur pada rapat soft launching website PINISI.\n\n"
        "Bidang fokus ketiga adalah dukungan sarana prasarana dan siaran langsung kedinasan. Saya bertugas sebagai sub-operator dan navigator visual materi presentasi pada siaran "
        "Talkshow SPAM Regional Mamminasata Mengalir melalui platform KLOP PU, serta membantu penyiapan sarana audio-visual untuk produksi rekaman podcast edukasi kedinasan di Balai.\n\n"
        "Seluruh rekapitulasi penugasan ini telah terangkum secara sistematis pada tabel matriks di hadapan Bapak/Ibu sekalian, didukung dokumentasi konfigurasi sistem dan kegiatan lapangan.\n\n"
        "Demikian seluruh rangkaian laporan kemajuan magang periode kedua, baik pengembangan fitur modul utama CMS SiDAENG maupun penugasan khusus penguatan infrastruktur dan sistem "
        "kedinasan Balai. Terima kasih yang sebesar-besarnya atas perhatian, arahan, dan dukungan Bapak, Ibu, dan teman-teman sekalian. Waktu selanjutnya saya kembalikan kepada forum untuk sesi diskusi dan tanya jawab."
    )
    set_notes(slide, notes_text)

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_pptx = os.path.join(
        base_dir,
        "Laporan_Bulanan_Magang_Syahril Akbar_Periode_2_2026-09-10_sd_2026-10-09.pptx"
    )

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    print("Building Slide 1 (Cover / Sampul)...")
    build_slide_1(prs, base_dir)

    print("Building Slide 2 (Dashboard Utama & RBAC)...")
    build_slide_2(prs, base_dir)

    print("Building Slide 3 (Modul Artikel & Feed Instagram)...")
    build_slide_3(prs, base_dir)

    print("Building Slide 4 (Modul TV Media Digital Signage)...")
    build_slide_4(prs, base_dir)

    print("Building Slide 5 (Direktori Linktree Kegiatan Diklat)...")
    build_slide_5(prs, base_dir)

    print("Building Slide 6 (Infrastruktur Server & Penugasan Khusus)...")
    build_slide_6(prs, base_dir)

    prs.save(output_pptx)
    print(f"Presentation generated successfully: {output_pptx}")
    print(f"Total Slides: {len(prs.slides)}")

if __name__ == "__main__":
    main()
