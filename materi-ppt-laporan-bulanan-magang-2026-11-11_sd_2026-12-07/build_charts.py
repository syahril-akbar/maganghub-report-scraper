"""Generate high-resolution data visualization charts for PINISI migration slides."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = Path(__file__).resolve().parent
CHARTS_DIR = BASE_DIR / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# Kementerian PU inspired palette
NAVY = "#0F2A4A"
BLUE = "#1D4ED8"
GOLD = "#EAB308"
TEAL = "#0D9488"
SLATE = "#475569"
LIGHT_BG = "#F8FAFC"
BORDER = "#CBD5E1"


def build_database_distribution_chart() -> Path:
    """Create horizontal bar chart of top migrated PINISI database tables."""
    tables = [
        ("notifications", 8415),
        ("monitoring_peserta", 2087),
        ("checklists", 1281),
        ("buktis", 477),
        ("wa_logs", 292),
        ("log_aktivitas", 255),
        ("template_sops", 181),
        ("pelatihan_user", 105),
        ("rekap_klops", 65),
        ("migrations", 46),
        ("monitoring_recaps", 34),
        ("pelatihans", 34),
        ("pengajars", 32),
        ("model_has_roles", 27),
        ("Lainnya (8 tabel inti)", 80),
    ]
    tables.reverse()
    labels = [t[0] for t in tables]
    values = [t[1] for t in tables]

    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor(LIGHT_BG)

    colors = [NAVY if v >= 1000 else (BLUE if v >= 100 else TEAL) for v in values]
    bars = ax.barh(labels, values, color=colors, height=0.68, edgecolor="none")

    ax.set_xscale("log")
    ax.set_xlim(10, 22000)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color=BORDER)
    ax.set_axisbelow(True)

    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    for bar, val in zip(bars, values):
        ax.text(
            val * 1.12,
            bar.get_y() + bar.get_height() / 2,
            f"{val:,}".replace(",", "."),
            va="center",
            ha="left",
            fontsize=9.5,
            fontweight="bold",
            color=NAVY,
        )

    ax.set_title(
        "Distribusi Baris Data Terverifikasi (MySQL 8.0.45 VPS -> MariaDB 12.3.2 Server Balai)",
        fontsize=13,
        fontweight="bold",
        color=NAVY,
        loc="left",
        pad=14,
    )
    ax.set_xlabel("Jumlah Baris (Skala Logaritmik) - 100% Cocok Antarserver", fontsize=10, color=SLATE, labelpad=8)
    ax.tick_params(axis="y", labelsize=10, colors="#1E293B")
    ax.tick_params(axis="x", labelsize=9, colors=SLATE)

    legend_handles = [
        patches.Patch(color=NAVY, label=">= 1.000 baris (3 tabel)"),
        patches.Patch(color=BLUE, label="100 - 999 baris (5 tabel)"),
        patches.Patch(color=TEAL, label="< 100 baris (14 tabel)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor="white", edgecolor=BORDER, fontsize=9)

    fig.text(
        0.01,
        0.01,
        "Sumber: Verifikasi Database pinisi_qjtp5r (21 Nov 2026) | Total 35 Tabel: 22 Data Inti + 2 Live (sessions/cache) + 11 Sistem Kosong",
        fontsize=8.5,
        color=SLATE,
    )

    out_path = CHARTS_DIR / "migrasi_pinisi_database_chart.png"
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(out_path, dpi=220)
    plt.close(fig)
    return out_path


def build_kpi_summary_chart() -> Path:
    """Create a 4-card KPI summary infographic for PINISI migration."""
    fig, ax = plt.subplots(figsize=(11.5, 3.0), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.axis("off")

    cards = [
        ("35 / 35", "Tabel Database Cocok", "100% MySQL -> MariaDB", NAVY),
        ("334 / 334", "Berkas Storage Utuh", "avatars, bukti, pustaka, ttd", BLUE),
        ("274 Passed", "Automated Test Suite", "1 skipped | 1.469 assertions", TEAL),
        ("< 5 Menit", "Standby Rollback", "VPS php artisan down 24-72j", GOLD),
    ]

    width = 0.225
    gap = 0.025
    for idx, (metric, title, sub, accent) in enumerate(cards):
        x = 0.015 + idx * (width + gap)
        rect = patches.FancyBboxPatch(
            (x, 0.12),
            width,
            0.76,
            boxstyle="round,pad=0.015,rounding_size=0.03",
            facecolor=LIGHT_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
        ax.add_patch(rect)
        top_bar = patches.FancyBboxPatch(
            (x, 0.84),
            width,
            0.04,
            boxstyle="round,pad=0.005,rounding_size=0.01",
            facecolor=accent,
            edgecolor="none",
        )
        ax.add_patch(top_bar)

        ax.text(x + width / 2, 0.62, metric, ha="center", va="center", fontsize=20, fontweight="bold", color=NAVY)
        ax.text(x + width / 2, 0.39, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color="#1E293B")
        ax.text(x + width / 2, 0.23, sub, ha="center", va="center", fontsize=8.5, color=SLATE)

    out_path = CHARTS_DIR / "migrasi_pinisi_kpi_ringkasan.png"
    plt.tight_layout(pad=0.2)
    plt.savefig(out_path, dpi=220)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    p1 = build_database_distribution_chart()
    p2 = build_kpi_summary_chart()
    print(f"Generated: {p1.name}, {p2.name}")
