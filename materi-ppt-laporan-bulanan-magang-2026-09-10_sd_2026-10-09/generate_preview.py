import os
import re
import html

slide_dir = r"D:/MyProgram/maganghub-report-scraper/materi-ppt-laporan-bulanan-magang-2026-09-10_sd_2026-10-09"
files = sorted([f for f in os.listdir(slide_dir) if re.match(r"^\d{2}-.*\.md$", f)])

slides_data = []

for filename in files:
    filepath = os.path.join(slide_dir, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Split content and presenter notes
    parts = re.split(r'\n---\n+\*\*Catatan presenter:\*\*\n*', content, maxsplit=1)
    slide_body = parts[0].strip()
    notes = parts[1].strip() if len(parts) > 1 else ""
    if notes.startswith('"') and notes.endswith('"'):
        notes = notes[1:-1]
    
    # Extract title
    title_match = re.search(r'^#\s+(.+)$', slide_body, re.MULTILINE)
    title = title_match.group(1) if title_match else filename
    
    slides_data.append({
        "file": filename,
        "title": title,
        "body": slide_body,
        "notes": notes
    })

def md_to_html(md_text):
    lines = md_text.split('\n')
    out = []
    in_list = False
    in_sublist = False
    in_table = False
    in_img_grid = False
    in_img_card = False
    
    def close_blocks(except_block=None):
        nonlocal in_list, in_sublist, in_table, in_img_grid, in_img_card
        if except_block != 'sublist' and in_sublist:
            out.append('</ul>')
            in_sublist = False
        if except_block != 'list' and in_list:
            out.append('</ul>')
            in_list = False
        if except_block != 'table' and in_table:
            out.append('</tbody></table></div>')
            in_table = False
        if except_block != 'img' and in_img_card:
            out.append('</div>')
            in_img_card = False
        if except_block != 'img' and in_img_grid:
            out.append('</div>')
            in_img_grid = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_sublist:
                out.append('</ul>')
                in_sublist = False
            if in_list:
                out.append('</ul>')
                in_list = False
            if in_table:
                out.append('</tbody></table></div>')
                in_table = False
            continue

        # Tables: | col1 | col2 |
        if stripped.startswith('|') and stripped.endswith('|'):
            close_blocks('table')
            if re.match(r'^\|(\s*:?-+:?\s*\|)+$', stripped):
                continue
            raw_cells = [c.strip() for c in stripped.strip('|').split('|')]
            formatted_cells = []
            for cell in raw_cells:
                c = html.escape(cell)
                c = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', c)
                c = re.sub(r'\*(.*?)\*', r'<em>\1</em>', c)
                c = re.sub(r'`(.*?)`', r'<code>\1</code>', c)
                formatted_cells.append(c)
            if not in_table:
                out.append('<div class="table-wrapper"><table class="slide-table">')
                out.append('<thead><tr>' + ''.join(f'<th>{c}</th>' for c in formatted_cells) + '</tr></thead><tbody>')
                in_table = True
            else:
                out.append('<tr>' + ''.join(f'<td>{c}</td>' for c in formatted_cells) + '</tr>')
            continue
            
        # Images: ![alt](url)
        img_match = re.match(r'^!\[(.*?)\]\((.*?)\)$', stripped)
        if img_match:
            if in_sublist: out.append('</ul>'); in_sublist = False
            if in_list: out.append('</ul>'); in_list = False
            if in_table: out.append('</tbody></table></div>'); in_table = False
            if in_img_card: out.append('</div>'); in_img_card = False
            if not in_img_grid:
                out.append('<div class="img-grid">')
                in_img_grid = True
            alt, src = img_match.groups()
            out.append(f'<div class="img-card"><div class="img-box"><a href="{html.escape(src)}" target="_blank" rel="noopener" title="Klik untuk membuka gambar ukuran penuh"><img src="{html.escape(src)}" alt="{html.escape(alt)}" loading="lazy"></a><span class="img-caption">{html.escape(alt)}</span></div>')
            in_img_card = True
            continue
            
        # Image caption in italics *(caption)*
        caption_match = re.match(r'^\*\((.*?)\)\*$', stripped)
        if caption_match:
            caption_text = caption_match.group(1)
            if in_img_card:
                out.append(f'<p class="subcaption">{html.escape(caption_text)}</p></div>')
                in_img_card = False
            else:
                out.append(f'<p class="subcaption">{html.escape(caption_text)}</p>')
            continue
            
        # Horizontal Rule
        if re.match(r'^-{3,}$', stripped):
            close_blocks()
            out.append('<hr class="slide-hr">')
            continue

        # Headings
        if stripped.startswith('# '):
            close_blocks()
            out.append(f'<h1 class="slide-h1">{html.escape(stripped[2:])}</h1>')
            continue
        if stripped.startswith('## '):
            close_blocks()
            out.append(f'<h2 class="slide-h2">{html.escape(stripped[3:])}</h2>')
            continue
        if stripped.startswith('### '):
            close_blocks()
            out.append(f'<h3 class="slide-h3">{html.escape(stripped[4:])}</h3>')
            continue
            
        # Sub-list items: 4 spaces + - or *
        if re.match(r'^\s{2,4}[-\*]\s+', line):
            if in_table: out.append('</tbody></table></div>'); in_table = False
            if in_img_card: out.append('</div>'); in_img_card = False
            if in_img_grid: out.append('</div>'); in_img_grid = False
            text = re.sub(r'^\s{2,4}[-\*]\s+', '', line)
            text = html.escape(text)
            text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
            text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
            text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
            if not in_sublist:
                out.append('<ul class="sublist">')
                in_sublist = True
            out.append(f'<li>{text}</li>')
            continue
            
        # Main list items: - or *
        if re.match(r'^[-\*]\s+', stripped):
            if in_sublist: out.append('</ul>'); in_sublist = False
            if in_table: out.append('</tbody></table></div>'); in_table = False
            if in_img_card: out.append('</div>'); in_img_card = False
            if in_img_grid: out.append('</div>'); in_img_grid = False
            text = re.sub(r'^[-\*]\s+', '', stripped)
            text = html.escape(text)
            text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
            text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
            text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
            if not in_list:
                out.append('<ul class="mainlist">')
                in_list = True
            out.append(f'<li>{text}</li>')
            continue
            
        # Normal paragraphs
        close_blocks()
        p_text = html.escape(stripped)
        p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p_text)
        p_text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', p_text)
        p_text = re.sub(r'`(.*?)`', r'<code>\1</code>', p_text)
        out.append(f'<p class="slide-p">{p_text}</p>')
        
    close_blocks()
    return '\n'.join(out)

html_template = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Preview Materi Presentasi Evaluasi Magang Periode 2 (2026-09-10 s/d 2026-10-09)</title>
<style>
  :root {
    --brand-blue: #0B3D91;
    --brand-dark: #002255;
    --pu-yellow: #F59E0B;
    --pu-yellow-hover: #D97706;
    --surface-bg: #F8FAFC;
    --card-bg: #FFFFFF;
    --text-main: #1E293B;
    --text-muted: #64748B;
    --border-color: #E2E8F0;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: var(--surface-bg);
    color: var(--text-main);
    line-height: 1.5;
    padding-bottom: 60px;
  }
  header {
    background: var(--brand-blue);
    color: #fff;
    padding: 16px 24px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    position: sticky;
    top: 0;
    z-index: 100;
  }
  .header-content {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
  }
  .header-title h1 {
    font-size: 1.15rem;
    font-weight: 700;
    letter-spacing: -0.01em;
  }
  .header-title p {
    font-size: 0.8rem;
    color: #BFDBFE;
  }
  .nav-tabs {
    display: flex;
    gap: 6px;
    overflow-x: auto;
    max-width: 100%;
    padding-bottom: 4px;
  }
  .tab-btn {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    color: #fff;
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 500;
    cursor: pointer;
    white-space: nowrap;
    transition: all 0.15s ease;
  }
  .tab-btn:hover {
    background: rgba(255,255,255,0.25);
  }
  .tab-btn.active {
    background: var(--pu-yellow);
    color: #000;
    border-color: var(--pu-yellow);
    font-weight: 700;
  }
  .container {
    max-width: 1200px;
    margin: 24px auto;
    padding: 0 16px;
  }
  .deck-controls {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    background: #fff;
    padding: 10px 16px;
    border-radius: 8px;
    border: 1px solid var(--border-color);
  }
  .btn-group {
    display: flex;
    gap: 8px;
  }
  .ctrl-btn {
    background: var(--brand-blue);
    color: #fff;
    border: none;
    padding: 6px 14px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
  }
  .ctrl-btn:disabled {
    opacity: 0.4;
    cursor: not-allowed;
  }
  .slide-counter {
    font-weight: 700;
    font-size: 0.9rem;
    color: var(--brand-blue);
  }
  .slide-card {
    display: none;
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    overflow: hidden;
  }
  .slide-card.active {
    display: block;
  }
  .slide-header {
    background: #F1F5F9;
    padding: 16px 24px;
    border-bottom: 2px solid var(--pu-yellow);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .slide-header-badge {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    background: var(--brand-blue);
    color: #fff;
    padding: 3px 8px;
    border-radius: 4px;
  }
  .slide-header-file {
    font-family: monospace;
    font-size: 0.8rem;
    color: var(--text-muted);
  }
  .slide-body {
    padding: 28px;
  }
  .slide-h1 {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--brand-dark);
    margin-bottom: 12px;
    line-height: 1.25;
  }
  .slide-h2 {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--brand-blue);
    margin: 18px 0 10px 0;
  }
  .slide-p {
    font-size: 0.95rem;
    margin-bottom: 12px;
    color: #334155;
  }
  .mainlist {
    margin: 10px 0 16px 20px;
    font-size: 0.92rem;
  }
  .mainlist > li {
    margin-bottom: 8px;
    color: #1E293B;
  }
  .sublist {
    margin: 6px 0 8px 20px;
    list-style-type: circle;
  }
  .sublist > li {
    margin-bottom: 4px;
    color: #475569;
  }
  strong { color: #0F172A; font-weight: 600; }
  code {
    background: #F1F5F9;
    color: #B91C1C;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 0.85em;
    font-family: Consolas, monospace;
  }
  .slide-hr {
    border: none;
    border-top: 2px dashed #CBD5E1;
    margin: 24px 0;
  }
  /* Table Styles */
  .table-wrapper {
    margin: 16px 0 20px 0;
    overflow-x: auto;
    border-radius: 8px;
    border: 1px solid #CBD5E1;
    box-shadow: 0 2px 4px rgba(0,0,0,0.04);
  }
  .slide-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
    text-align: left;
    background: #FFFFFF;
  }
  .slide-table th {
    background: #0B3D91;
    color: #FFFFFF;
    padding: 10px 14px;
    font-weight: 600;
    border-bottom: 2px solid #F59E0B;
    white-space: nowrap;
  }
  .slide-table td {
    padding: 10px 14px;
    border-bottom: 1px solid #E2E8F0;
    vertical-align: top;
    line-height: 1.45;
  }
  .slide-table tr:nth-child(even) td {
    background: #F8FAFC;
  }
  .slide-table tr:hover td {
    background: #F1F5F9;
  }

  /* Grid for side-by-side screenshots */
  .img-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(440px, 1fr));
    gap: 16px;
    margin: 16px 0 20px 0;
  }
  .img-card {
    display: flex;
    flex-direction: column;
  }
  .img-card .img-box {
    margin: 0;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .img-card .img-box img {
    max-height: 380px;
    width: 100%;
    object-fit: contain;
    background: #0B1329;
  }
  .img-card .subcaption {
    margin: 6px 0 0 0;
    font-size: 0.8rem;
    color: #64748B;
  }

  .img-box {
    margin: 20px 0 6px 0;
    background: #0F172A;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid #CBD5E1;
    box-shadow: 0 4px 6px rgba(0,0,0,0.07);
    text-align: center;
  }
  .img-box img {
    max-width: 100%;
    max-height: 560px;
    height: auto;
    display: block;
    margin: 0 auto;
    object-fit: contain;
  }
  .img-caption {
    display: block;
    background: #1E293B;
    color: #F8FAFC;
    font-size: 0.8rem;
    font-weight: 600;
    padding: 6px 12px;
    text-align: left;
  }
  .subcaption {
    font-size: 0.82rem;
    color: #64748B;
    font-style: italic;
    margin-bottom: 16px;
    padding-left: 4px;
  }
  .notes-section {
    background: #FFFBEB;
    border-top: 2px solid var(--pu-yellow);
    padding: 20px 28px;
  }
  .notes-header {
    font-size: 0.85rem;
    font-weight: 700;
    color: #92400E;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .notes-content {
    font-size: 0.92rem;
    line-height: 1.6;
    color: #451A03;
    white-space: pre-line;
  }
  .keyboard-hint {
    text-align: center;
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 12px;
  }
</style>
</head>
<body>

<header>
  <div class="header-content">
    <div class="header-title">
      <h1>Kementerian PU — Balai Pengembangan Kompetensi Wilayah VIII Makassar</h1>
      <p>Pratinjau Materi Presentasi Evaluasi Magang Periode 2 (10 Sept – 09 Okt 2026)</p>
    </div>
    <nav class="nav-tabs" id="tabNav">
      <!-- Generated tab buttons -->
    </nav>
  </div>
</header>

<div class="container">
  <div class="deck-controls">
    <div class="btn-group">
      <button class="ctrl-btn" id="prevBtn" onclick="prevSlide()">◀ Sebelumnya</button>
      <button class="ctrl-btn" id="nextBtn" onclick="nextSlide()">Berikutnya ▶</button>
    </div>
    <div class="slide-counter" id="slideCounter">Slide 1 dari 6</div>
    <div>
      <button class="ctrl-btn" style="background:#475569;" onclick="toggleNotes()">Toggle Catatan Presenter</button>
    </div>
  </div>

  <div id="deckContainer">
    <!-- Generated slides -->
  </div>

  <p class="keyboard-hint">Navigasi keyboard aktif: Tekan tombol panah ◀ [Kiri] dan ▶ [Kanan] untuk berpindah slide.</p>
</div>

<script>
  let currentSlide = 0;
  const slides = document.querySelectorAll('.slide-card');
  const tabs = document.querySelectorAll('.tab-btn');
  const total = slides.length;

  function showSlide(idx) {
    if (idx < 0) idx = 0;
    if (idx >= total) idx = total - 1;
    currentSlide = idx;

    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    tabs.forEach((t, i) => t.classList.toggle('active', i === idx));

    document.getElementById('slideCounter').textContent = `Slide ${idx + 1} dari ${total}`;
    document.getElementById('prevBtn').disabled = (idx === 0);
    document.getElementById('nextBtn').disabled = (idx === total - 1);
    
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function nextSlide() { showSlide(currentSlide + 1); }
  function prevSlide() { showSlide(currentSlide - 1); }

  function toggleNotes() {
    const notes = document.querySelectorAll('.notes-section');
    notes.forEach(n => {
      n.style.display = (n.style.display === 'none') ? 'block' : 'none';
    });
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'PageDown') nextSlide();
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') prevSlide();
  });

  if (window.location.hash) {
    const targetIdx = parseInt(window.location.hash.replace('#slide-', ''));
    if (!isNaN(targetIdx)) showSlide(targetIdx);
  }
</script>
</body>
</html>
"""

# Build slides HTML and tab buttons
tabs_html = []
slides_html = []

for idx, item in enumerate(slides_data):
    clean_title = re.sub(r'^[0-9]+-', '', item['file'].replace('.md', '')).replace('-', ' ').title()
    tab_btn = f'<button class="tab-btn{" active" if idx == 0 else ""}" onclick="showSlide({idx})">{idx+1}. {clean_title}</button>'
    tabs_html.append(tab_btn)
    
    body_html = md_to_html(item['body'])
    notes_html = f"""
    <div class="notes-section">
      <div class="notes-header">🎤 Catatan Presenter (Naskah Kedinasan)</div>
      <div class="notes-content">{html.escape(item['notes'])}</div>
    </div>
    """ if item['notes'] else ""
    
    card = f"""
    <div class="slide-card{" active" if idx == 0 else ""}" id="slide-{idx}">
      <div class="slide-header">
        <span class="slide-header-badge">Slide {idx+1} dari {len(slides_data)}</span>
        <span class="slide-header-file">{html.escape(item['file'])}</span>
      </div>
      <div class="slide-body">
        {body_html}
      </div>
      {notes_html}
    </div>
    """
    slides_html.append(card)

full_html = html_template.replace('<!-- Generated tab buttons -->', '\n'.join(tabs_html))
full_html = full_html.replace('<!-- Generated slides -->', '\n'.join(slides_html))

output_path = os.path.join(slide_dir, "preview.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(full_html)

print(f"Generated {output_path} successfully. Total slides: {len(slides_data)}")
