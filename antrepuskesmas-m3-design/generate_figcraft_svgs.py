#!/usr/bin/env python3
"""Generate clean, layered, editable 360x800 Android M3 SVG artboards for AntrePuskesmas (FigCraft import)."""
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figcraft-svg")
os.makedirs(OUT_DIR, exist_ok=True)

# Material Design 3 Light Tokens — AntrePuskesmas
C = {
    "primary": "#0D9488",
    "primaryDark": "#0F766E",
    "onPrimary": "#FFFFFF",
    "mint": "#CCFBF1",
    "onMint": "#115E59",
    "bg": "#F8FAFC",
    "surface": "#FFFFFF",
    "surfaceVar": "#F1F5F9",
    "text": "#0F172A",
    "muted": "#475569",
    "outline": "#94A3B8",
    "outlineVar": "#E2E8F0",
    "warn": "#D97706",
    "warnBg": "#FEF3C7",
    "warnText": "#92400E",
    "err": "#DC2626",
    "errBg": "#FEE2E2",
    "errText": "#991B1B",
    "ok": "#15803D",
    "okBg": "#DCFCE7",
}

FONT = "Plus Jakarta Sans, Roboto, -apple-system, Helvetica, Arial, sans-serif"

ICONS = {
    "cross": "M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-1 11h-4v4h-4v-4H6v-4h4V6h4v4h4v4z",
    "shield": "M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z",
    "mail": "M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z",
    "lock": "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z",
    "eye": "M12 4.5C7 4.5 2.73 7.61 1 12c1.73 4.39 6 7.5 11 7.5s9.27-3.11 11-7.5c-1.73-4.39-6-7.5-11-7.5zM12 17c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5zm0-8c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z",
    "sync": "M12 4V1L8 5l4 4V6c3.31 0 6 2.69 6 6 0 1.01-.25 1.97-.7 2.8l1.46 1.46A7.93 7.93 0 0 0 20 12c0-4.42-3.58-8-8-8zm0 14c-3.31 0-6-2.69-6-6 0-1.01.25-1.97.7-2.8L5.24 7.74A7.93 7.93 0 0 0 4 12c0 4.42 3.58 8 8 8v3l4-4-4-4v3z",
    "checkCircle": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z",
    "clock": "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z",
    "calPlus": "M19 3h-1V1h-2v2H8V1H6v2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 16H5V8h14v11zm-7-2h2v-3h3v-2h-3V9h-2v3H9v2h3z",
    "chevronRight": "M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z",
    "back": "M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z",
    "info": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-6h2v6zm0-8h-2V7h2v2z",
    "cloudDone": "M19.35 10.04A7.49 7.49 0 0 0 12 4C9.11 4 6.6 5.64 5.35 8.04A5.994 5.994 0 0 0 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM10 17l-3.5-3.5 1.41-1.41L10 14.17 15.18 9l1.41 1.41L10 17z",
    "warnCircle": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z",
    "home": "M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z",
    "ticket": "M22 10V6c0-1.11-.9-2-2-2H4c-1.1 0-1.99.89-1.99 2v4c1.1 0 1.99.9 1.99 2s-.89 2-2 2v4c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2v-4c-1.1 0-2-.9-2-2s.9-2 2-2zm-9 7.5h-2v-2h2v2zm0-4.5h-2v-2h2v2zm0-4.5h-2v-2h2v2z",
    "person": "M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z",
}


def rect(x, y, w, h, fill, rx=0, stroke=None, sw=1, dash=None, lid=None):
    attrs = [f'x="{x}"', f'y="{y}"', f'width="{w}"', f'height="{h}"', f'fill="{fill}"']
    if rx:
        attrs.append(f'rx="{rx}"')
    if stroke:
        attrs.append(f'stroke="{stroke}" stroke-width="{sw}"')
    if dash:
        attrs.append(f'stroke-dasharray="{dash}"')
    if lid:
        attrs.append(f'id="{escape(lid)}"')
    return f'<rect {" ".join(attrs)}/>'


def circle(cx, cy, r, fill, stroke=None, sw=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{s}/>'


def line(x1, y1, x2, y2, stroke=C["outlineVar"], sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def txt(x, y, text, size=14, weight=400, fill=C["text"], anchor="start", lid=None):
    attrs = [
        f'x="{x}"', f'y="{y}"',
        f'font-family="{FONT}"', f'font-size="{size}"', f'font-weight="{weight}"',
        f'fill="{fill}"', f'text-anchor="{anchor}"'
    ]
    if lid:
        attrs.append(f'id="{escape(lid)}"')
    return f'<text {" ".join(attrs)}>{escape(str(text))}</text>'


def icon(name, x, y, fill, scale=0.75):
    return f'<g transform="translate({x},{y}) scale({scale})"><path d="{ICONS[name]}" fill="{fill}"/></g>'


def pill(x, y, w, h, label, bg, fg, icon_name=None):
    out = [f'<g id="Pill_{escape(label[:18])}">', rect(x, y, w, h, bg, rx=h // 2)]
    if icon_name:
        out.append(icon(icon_name, x + 9, y + (h - 14) / 2, fg, scale=0.58))
        out.append(txt(x + 28, y + h / 2 + 4, label, size=11.5, weight=700, fill=fg))
    else:
        out.append(txt(x + w / 2, y + h / 2 + 4, label, size=11.5, weight=700, fill=fg, anchor="middle"))
    out.append('</g>')
    return "".join(out)


def button(x, y, w, h, label, bg, fg, stroke=None, rx=14):
    return (
        f'<g id="Btn_{escape(label[:18])}">'
        + rect(x, y, w, h, bg, rx=rx, stroke=stroke, sw=1.5 if stroke else 0)
        + txt(x + w / 2, y + h / 2 + 5, label, size=15, weight=700, fill=fg, anchor="middle")
        + '</g>'
    )


def chrome(active_tab=None):
    out = []
    out.append(rect(0, 0, 360, 800, C["bg"], lid="Background"))
    # Android Status Bar (28px)
    out.append('<g id="AndroidStatusBar">')
    out.append(rect(0, 0, 360, 28, C["surface"]))
    out.append(txt(18, 18, "09:10", size=12, weight=600, fill=C["muted"]))
    out.append(txt(342, 18, "Wi-Fi  •  92%", size=12, weight=600, fill=C["muted"], anchor="end"))
    out.append('</g>')

    # Optional M3 Bottom Navigation Bar (72px above 16px gesture bar -> y=712..784)
    if active_tab:
        out.append('<g id="BottomNavigationBar">')
        out.append(rect(0, 712, 360, 72, C["surface"]))
        out.append(line(0, 712, 360, 712, C["outlineVar"]))
        tabs = [
            ("Beranda", "home", 60),
            ("Antrean", "ticket", 180),
            ("Profil", "person", 300),
        ]
        for label, ic, cx in tabs:
            sel = label == active_tab
            out.append(f'<g id="Tab_{label}">')
            if sel:
                out.append(rect(cx - 28, 722, 56, 30, C["mint"], rx=15))
                out.append(icon(ic, cx - 10, 727, C["onMint"], scale=0.83))
                out.append(txt(cx, 769, label, size=12, weight=700, fill=C["primaryDark"], anchor="middle"))
            else:
                out.append(icon(ic, cx - 10, 727, C["muted"], scale=0.83))
                out.append(txt(cx, 769, label, size=12, weight=600, fill=C["muted"], anchor="middle"))
            out.append('</g>')
        out.append('</g>')

    # Android Gesture Bar (16px -> y=784..800)
    out.append('<g id="AndroidGestureBar">')
    out.append(rect(0, 784, 360, 16, C["surface"]))
    out.append(rect(132, 790, 96, 4, C["outline"], rx=2))
    out.append('</g>')
    return "\n".join(out)


def top_bar(title, back=False, right_pill=None):
    out = ['<g id="TopAppBar">', rect(0, 28, 360, 56, C["surface"]), line(0, 84, 360, 84, C["outlineVar"])]
    if back:
        out.append(icon("back", 16, 45, C["text"], scale=0.9))
        out.append(txt(52, 62, title, size=18, weight=700, fill=C["text"]))
    else:
        out.append(txt(16, 62, title, size=18, weight=700, fill=C["text"]))
    if right_pill:
        out.append(right_pill)
    out.append('</g>')
    return "\n".join(out)


def qr_svg(ox, oy, mod=6):
    size = 21
    grid = [[0] * size for _ in range(size)]

    def finder(fx, fy):
        for r in range(7):
            for c in range(7):
                border = r in (0, 6) or c in (0, 6)
                center = 2 <= r <= 4 and 2 <= c <= 4
                grid[fy + r][fx + c] = 1 if (border or center) else 0

    finder(0, 0)
    finder(14, 0)
    finder(0, 14)

    pattern = [
        "0101101", "1010011", "0111010", "1100101", "0011110",
        "1010101", "0110011", "1101001", "0101110", "1001011",
        "1110100", "0011011", "1011101"
    ]
    for r in range(size):
        for c in range(size):
            if (r < 8 and c < 8) or (r < 8 and c >= 13) or (r >= 13 and c < 8):
                continue
            row_s = pattern[(r * 3 + c) % len(pattern)]
            grid[r][c] = 1 if row_s[(r + c) % len(row_s)] == "1" else 0

    out = [f'<g id="QRCode" transform="translate({ox},{oy})">']
    total = size * mod + 16
    out.append(rect(0, 0, total, total, "#FFFFFF", rx=12, stroke=C["outlineVar"], sw=1.5))
    for r in range(size):
        for c in range(size):
            if grid[r][c]:
                out.append(rect(8 + c * mod, 8 + r * mod, mod, mod, C["text"]))
    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 1: LOGIN AKUN BPJS
# =========================================================================
def screen_01_login():
    out = [chrome(active_tab=None), '<g id="Screen_01_Login">']
    # Brand Emblem
    out.append(rect(20, 64, 56, 56, C["primary"], rx=16, lid="BrandEmblem"))
    out.append(icon("cross", 34, 78, C["onPrimary"], scale=1.18))
    out.append(txt(20, 152, "AntrePuskesmas", size=24, weight=800, fill=C["text"]))
    out.append(pill(20, 166, 224, 28, "Terintegrasi JKN / BPJS Kesehatan", C["mint"], C["onMint"], "shield"))
    out.append(txt(20, 220, "Masuk menggunakan email akun BPJS", size=14, weight=400, fill=C["muted"]))
    out.append(txt(20, 240, "Kesehatan yang terdaftar.", size=14, weight=400, fill=C["muted"]))

    # Email Field
    out.append(txt(20, 286, "Email BPJS", size=14, weight=600, fill=C["text"]))
    out.append(rect(20, 296, 320, 50, C["surface"], rx=12, stroke=C["outline"], sw=1.5))
    out.append(icon("mail", 34, 311, C["muted"], scale=0.82))
    out.append(txt(64, 326, "budi.santoso@email.id", size=14, weight=500, fill=C["text"]))

    # Password Field
    out.append(txt(20, 374, "Kata Sandi", size=14, weight=600, fill=C["text"]))
    out.append(rect(20, 384, 320, 50, C["surface"], rx=12, stroke=C["outline"], sw=1.5))
    out.append(icon("lock", 34, 399, C["muted"], scale=0.82))
    out.append(txt(64, 415, "••••••••••••", size=15, weight=700, fill=C["text"]))
    out.append(icon("eye", 304, 399, C["muted"], scale=0.82))

    # Forgot link
    out.append(txt(340, 462, "Lupa kata sandi?", size=14, weight=700, fill=C["primaryDark"], anchor="end"))

    # Primary CTA
    out.append(button(20, 492, 320, 52, "Masuk", C["primary"], C["onPrimary"]))

    # Footer sync info
    out.append(rect(20, 672, 320, 78, C["surfaceVar"], rx=12))
    out.append(icon("sync", 34, 688, C["primaryDark"], scale=0.78))
    out.append(txt(62, 698, "Data Faskes 1 dan status kepesertaan", size=13, weight=500, fill=C["muted"]))
    out.append(txt(62, 716, "BPJS Anda akan disinkronkan secara", size=13, weight=500, fill=C["muted"]))
    out.append(txt(62, 734, "otomatis setelah masuk.", size=13, weight=500, fill=C["muted"]))

    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 2: BERANDA (HOME)
# =========================================================================
def screen_02_home():
    out = [chrome(active_tab="Beranda"), '<g id="Screen_02_Beranda">']
    # Header greeting
    out.append(txt(16, 56, "Minggu, 6 Desember 2026", size=13, weight=500, fill=C["muted"]))
    out.append(txt(16, 82, "Halo, Budi Santoso", size=21, weight=800, fill=C["text"]))
    out.append(circle(320, 68, 22, C["primary"], stroke=C["mint"], sw=2.5))
    out.append(txt(320, 73, "BS", size=14, weight=700, fill=C["onPrimary"], anchor="middle"))

    # Top Status Card (BPJS Aktif + Faskes 1)
    out.append(rect(16, 104, 328, 126, C["surface"], rx=16, stroke=C["outlineVar"]))
    out.append(pill(30, 118, 98, 26, "BPJS Aktif", C["okBg"], C["ok"], "checkCircle"))
    out.append(txt(330, 136, "No. 0001 8492 03841", size=12.5, weight=600, fill=C["muted"], anchor="end"))
    out.append(line(30, 158, 330, 158, C["outlineVar"]))
    out.append(txt(30, 182, "Faskes 1: Puskesmas Kecamatan Tebet", size=14.5, weight=700, fill=C["text"]))
    out.append(icon("clock", 30, 194, C["primaryDark"], scale=0.68))
    out.append(txt(52, 208, "Buka: 07.30 - 15.00 WIB", size=13.5, weight=500, fill=C["muted"]))

    # Hero CTA Card
    out.append(rect(16, 246, 328, 78, C["primary"], rx=16, lid="HeroCTA_AmbilAntrean"))
    out.append(rect(30, 261, 48, 48, "#1CA599", rx=12))
    out.append(icon("calPlus", 42, 273, C["onPrimary"], scale=1.0))
    out.append(txt(92, 281, "Ambil Antrean Online", size=16, weight=800, fill=C["onPrimary"]))
    out.append(txt(92, 301, "Daftar poli tanpa antre di loket", size=13, weight=500, fill="#E6FFFA"))
    out.append(icon("chevronRight", 314, 274, C["onPrimary"], scale=0.95))

    # Active Queue Summary Card
    out.append(rect(16, 340, 328, 102, C["mint"], rx=16, stroke="#5EEAD4"))
    out.append(txt(30, 362, "ANTREAN AKTIF", size=11.5, weight=800, fill=C["onMint"]))
    out.append(txt(330, 362, "Belum Check-in", size=11.5, weight=700, fill=C["onMint"], anchor="end"))
    out.append(txt(30, 386, "Antrean Hari Ini: A-019 • Poli Umum", size=14.5, weight=800, fill=C["onMint"]))
    out.append(txt(30, 405, "Estimasi 25 menit", size=14, weight=700, fill=C["onMint"]))
    out.append(txt(30, 428, "Lihat Tiket & QR Check-in", size=13, weight=700, fill=C["primaryDark"]))

    # Jadwal Layanan Hari Ini
    out.append(txt(16, 474, "Jadwal Layanan Hari Ini", size=15, weight=700, fill=C["text"]))
    out.append(rect(16, 488, 328, 134, C["surface"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(30, 514, "Sesi Pagi (Umum, Gigi, KIA, Lansia)", size=13.5, weight=700, fill=C["text"]))
    out.append(txt(30, 533, "Pendaftaran online dibuka 06.00 WIB", size=12, weight=500, fill=C["muted"]))
    out.append(txt(330, 514, "08.00-11.30", size=12.5, weight=700, fill=C["primaryDark"], anchor="end"))
    out.append(line(30, 554, 330, 554, C["outlineVar"]))
    out.append(txt(30, 578, "Sesi Siang (Poli Umum & Gigi)", size=13.5, weight=700, fill=C["text"]))
    out.append(txt(30, 597, "Check-in loket maks. 14.30 WIB", size=12, weight=500, fill=C["muted"]))
    out.append(txt(330, 578, "13.00-15.00", size=12.5, weight=700, fill=C["primaryDark"], anchor="end"))

    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 3: PILIH POLI & JADWAL
# =========================================================================
def screen_03_select():
    out = [chrome(active_tab=None), top_bar("Ambil Antrean", back=True), '<g id="Screen_03_PilihPoli">']

    # Section 1: Pilih Pasien
    out.append(txt(16, 110, "1. Pilih Pasien", size=15, weight=700, fill=C["text"]))
    # Selected patient
    out.append(rect(16, 122, 160, 62, C["mint"], rx=12, stroke=C["primary"], sw=1.8))
    out.append(txt(28, 147, "Budi Santoso", size=14, weight=700, fill=C["onMint"]))
    out.append(txt(28, 167, "(Diri Sendiri)", size=12, weight=600, fill=C["onMint"]))
    # Second patient
    out.append(rect(184, 122, 160, 62, C["surface"], rx=12, stroke=C["outlineVar"], sw=1.5))
    out.append(txt(196, 147, "Siti Aminah", size=14, weight=700, fill=C["text"]))
    out.append(txt(196, 167, "(Ibu - 1 KK)", size=12, weight=500, fill=C["muted"]))

    # Section 2: Tanggal & Sesi
    out.append(txt(16, 212, "2. Tanggal & Sesi Kunjungan", size=15, weight=700, fill=C["text"]))
    # Date chips
    out.append(rect(16, 224, 160, 44, C["mint"], rx=12, stroke=C["primary"], sw=1.8))
    out.append(txt(96, 251, "Hari Ini, 6 Des", size=13.5, weight=700, fill=C["onMint"], anchor="middle"))
    out.append(rect(184, 224, 160, 44, C["surface"], rx=12, stroke=C["outlineVar"], sw=1.5))
    out.append(txt(264, 251, "Besok, 7 Des", size=13.5, weight=700, fill=C["text"], anchor="middle"))
    # Session pills
    out.append(rect(16, 276, 160, 50, C["mint"], rx=12, stroke=C["primary"], sw=1.8))
    out.append(txt(96, 298, "Sesi Pagi", size=13.5, weight=700, fill=C["onMint"], anchor="middle"))
    out.append(txt(96, 315, "08.00-11.30", size=12, weight=600, fill=C["onMint"], anchor="middle"))
    out.append(rect(184, 276, 160, 50, C["surface"], rx=12, stroke=C["outlineVar"], sw=1.5))
    out.append(txt(264, 298, "Sesi Siang", size=13.5, weight=700, fill=C["text"], anchor="middle"))
    out.append(txt(264, 315, "13.00-15.00", size=12, weight=500, fill=C["muted"], anchor="middle"))

    # Section 3: Pilih Poli
    out.append(txt(16, 354, "3. Pilih Poli Tujuan", size=15, weight=700, fill=C["text"]))
    out.append(txt(344, 354, "Kuota real-time", size=12, weight=600, fill=C["primaryDark"], anchor="end"))

    clinics = [
        ("Poli Umum", "dr. Ratna Dewi", "Tersisa 8 kuota", C["mint"], C["onMint"], True, False, None),
        ("Poli Gigi", "drg. Hendra Wijaya", "Tersisa 3 kuota", C["warnBg"], C["warnText"], False, False, None),
        ("Poli KIA (Ibu & Anak)", "Bidan Lestari, S.Tr.Keb", "Tersisa 6 kuota", C["mint"], C["onMint"], False, False, None),
        ("Poli Lansia", "dr. Agus Pratama", "Kuota Penuh", C["errBg"], C["errText"], False, True, "Cek Jadwal Besok"),
    ]
    cy = 368
    for name, doc, badge_txt, bbg, bfg, sel, dis, link_txt in clinics:
        h = 84 if link_txt else 68
        card_bg = C["mint"] if sel else (C["surfaceVar"] if dis else C["surface"])
        card_stroke = C["primary"] if sel else C["outlineVar"]
        sw = 1.8 if sel else 1.2
        out.append(rect(16, cy, 328, h, card_bg, rx=16, stroke=card_stroke, sw=sw))
        out.append(txt(30, cy + 28, name, size=14.5, weight=700, fill=C["muted"] if dis else C["text"]))
        out.append(txt(30, cy + 48, doc, size=12.5, weight=500, fill=C["muted"]))
        pw = 104 if not dis else 94
        out.append(pill(330 - pw, cy + 16, pw, 24, badge_txt, bbg, bfg))
        if link_txt:
            out.append(txt(330, cy + 64, link_txt, size=12.5, weight=700, fill=C["primaryDark"], anchor="end"))
        cy += h + 10

    # Sticky bottom bar
    out.append(rect(0, 710, 360, 74, C["surface"]))
    out.append(line(0, 710, 360, 710, C["outlineVar"]))
    out.append(button(16, 722, 328, 50, "Lanjut", C["primary"], C["onPrimary"]))

    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 4: KONFIRMASI ANTREAN
# =========================================================================
def screen_04_confirm():
    out = [chrome(active_tab=None), top_bar("Konfirmasi Antrean", back=True), '<g id="Screen_04_Konfirmasi">']

    # Summary Card
    out.append(rect(16, 102, 328, 224, C["surface"], rx=16, stroke=C["outlineVar"]))
    rows = [
        ("Nama Pasien", "Budi Santoso"),
        ("Nomor BPJS", "0001 8492 03841"),
        ("Faskes", "Puskesmas Kec. Tebet"),
        ("Poli Tujuan", "Poli Umum"),
        ("Tanggal & Sesi", "Minggu, 6 Des • Sesi Pagi"),
    ]
    ry = 132
    for idx, (k, v) in enumerate(rows):
        out.append(txt(32, ry, k, size=13.5, weight=500, fill=C["muted"]))
        out.append(txt(328, ry, v, size=13.5, weight=700, fill=C["text"], anchor="end"))
        if idx < len(rows) - 1:
            out.append(line(32, ry + 14, 328, ry + 14, C["outlineVar"]))
        ry += 41

    # Keluhan Singkat (Opsional)
    out.append(txt(16, 356, "Keluhan Singkat (Opsional)", size=14, weight=600, fill=C["text"]))
    out.append(rect(16, 368, 328, 96, C["surface"], rx=12, stroke=C["outline"], sw=1.5))
    out.append(txt(30, 394, "Contoh: Demam dan batuk sejak 2 hari", size=13.5, weight=400, fill=C["outline"]))
    out.append(txt(30, 414, "lalu", size=13.5, weight=400, fill=C["outline"]))

    # Notice Box
    out.append(rect(16, 484, 328, 82, C["warnBg"], rx=12))
    out.append(icon("info", 30, 500, C["warnText"], scale=0.85))
    out.append(txt(58, 508, "Harap lakukan scan QR Check-in di", size=13, weight=700, fill=C["warnText"]))
    out.append(txt(58, 527, "loket Puskesmas minimal 15 menit", size=13, weight=700, fill=C["warnText"]))
    out.append(txt(58, 546, "sebelum giliran.", size=13, weight=700, fill=C["warnText"]))

    # Sticky bottom bar
    out.append(rect(0, 710, 360, 74, C["surface"]))
    out.append(line(0, 710, 360, 710, C["outlineVar"]))
    out.append(button(16, 722, 328, 50, "Konfirmasi & Ambil Nomor", C["primary"], C["onPrimary"]))

    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 5: TIKET & LIVE QUEUE
# =========================================================================
def screen_05_ticket():
    offline_pill = pill(212, 43, 132, 26, "Tersimpan Offline", C["mint"], C["onMint"], "cloudDone")
    out = [chrome(active_tab="Antrean"), top_bar("Tiket Antrean", back=False, right_pill=offline_pill), '<g id="Screen_05_Tiket">']

    # Boarding Pass Card
    out.append(rect(16, 100, 328, 528, C["surface"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(180, 128, "Nomor Antrean Anda", size=13, weight=600, fill=C["muted"], anchor="middle"))
    out.append(txt(180, 180, "A-019", size=48, weight=800, fill=C["primaryDark"], anchor="middle"))
    out.append(txt(180, 208, "Poli Umum • Budi Santoso", size=15, weight=700, fill=C["text"], anchor="middle"))
    out.append(txt(180, 228, "Puskesmas Kecamatan Tebet • Minggu, 6 Des", size=12.5, weight=500, fill=C["muted"], anchor="middle"))

    # Live comparison boxes
    out.append(rect(32, 246, 142, 62, C["surfaceVar"], rx=12))
    out.append(txt(103, 268, "Sedang Dilayani", size=12, weight=500, fill=C["muted"], anchor="middle"))
    out.append(txt(103, 294, "A-012", size=17, weight=800, fill=C["text"], anchor="middle"))

    out.append(rect(186, 246, 142, 62, C["surfaceVar"], rx=12))
    out.append(txt(257, 268, "Estimasi Tunggu", size=12, weight=500, fill=C["muted"], anchor="middle"))
    out.append(txt(257, 294, "±25 Menit", size=17, weight=800, fill=C["text"], anchor="middle"))

    # Perforated Divider
    out.append(line(32, 330, 328, 330, C["outlineVar"], sw=2, dash="6,5"))
    out.append(circle(16, 330, 10, C["bg"], stroke=C["outlineVar"], sw=1))
    out.append(circle(344, 330, 10, C["bg"], stroke=C["outlineVar"], sw=1))

    # Status Badge
    out.append(pill(86, 350, 188, 28, "Belum Check-in di Lokasi", C["warnBg"], C["warnText"], "warnCircle"))

    # QR Code (142x142 centered -> x=109, y=392)
    out.append(qr_svg(109, 392, mod=6))

    # Helper text
    out.append(txt(180, 560, "Tunjukkan QR ini ke mesin anjungan atau", size=13, weight=500, fill=C["muted"], anchor="middle"))
    out.append(txt(180, 579, "loket Puskesmas untuk check-in", size=13, weight=500, fill=C["muted"], anchor="middle"))

    # Outlined Danger Button
    out.append(button(16, 644, 328, 50, "Batalkan Antrean", C["surface"], C["err"], stroke=C["err"]))

    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# SCREEN 6: RIWAYAT & PROFIL
# =========================================================================
def screen_06_profile():
    out = [chrome(active_tab="Profil"), top_bar("Profil & Riwayat", back=False), '<g id="Screen_06_Profil">']

    # Virtual BPJS Card
    out.append(rect(16, 100, 328, 138, C["primary"], rx=16, lid="VirtualBPJSCard"))
    out.append(txt(34, 126, "Kartu Digital JKN-KIS", size=12, weight=700, fill="#CCFBF1"))
    out.append(pill(232, 110, 96, 24, "BPJS Aktif", "#1CA599", C["onPrimary"], "checkCircle"))
    out.append(txt(34, 162, "Budi Santoso", size=20, weight=800, fill=C["onPrimary"]))
    out.append(txt(34, 184, "BPJS Aktif • Kelas 2 • 0001 8492 03841", size=12.5, weight=600, fill="#E6FFFA"))
    out.append(line(34, 200, 326, 200, "#2DD4BF", sw=1))
    out.append(txt(34, 222, "Faskes 1: Puskesmas Kecamatan Tebet", size=13, weight=600, fill=C["onPrimary"]))

    # Section: Anggota Keluarga (1 KK)
    out.append(txt(16, 270, "Anggota Keluarga (1 KK)", size=15, weight=700, fill=C["text"]))
    out.append(txt(344, 270, "+ Tambah", size=14, weight=700, fill=C["primaryDark"], anchor="end"))

    out.append(rect(16, 284, 328, 132, C["surface"], rx=16, stroke=C["outlineVar"]))
    # Member 1
    out.append(txt(32, 312, "Budi Santoso", size=14, weight=700, fill=C["text"]))
    out.append(txt(32, 332, "Kepala Keluarga • 0001 8492 03841", size=12.5, weight=500, fill=C["muted"]))
    out.append(pill(276, 304, 52, 24, "Aktif", C["mint"], C["onMint"]))
    out.append(line(16, 350, 344, 350, C["outlineVar"]))
    # Member 2
    out.append(txt(32, 378, "Siti Aminah", size=14, weight=700, fill=C["text"]))
    out.append(txt(32, 398, "Ibu • 1 KK • 0001 8492 03842", size=12.5, weight=500, fill=C["muted"]))
    out.append(pill(276, 370, 52, 24, "Aktif", C["mint"], C["onMint"]))

    # Section: Riwayat Kunjungan
    out.append(txt(16, 448, "Riwayat Kunjungan", size=15, weight=700, fill=C["text"]))
    out.append(rect(16, 462, 328, 132, C["surface"], rx=16, stroke=C["outlineVar"]))
    # Visit 1
    out.append(txt(32, 490, "Poli Umum", size=14, weight=700, fill=C["text"]))
    out.append(txt(32, 510, "18 Nov 2026 • Budi Santoso", size=12.5, weight=500, fill=C["muted"]))
    out.append(pill(250, 482, 78, 24, "Selesai", C["okBg"], C["ok"], "checkCircle"))
    out.append(line(16, 528, 344, 528, C["outlineVar"]))
    # Visit 2
    out.append(txt(32, 556, "Poli Gigi", size=14, weight=700, fill=C["text"]))
    out.append(txt(32, 576, "04 Okt 2026 • Budi Santoso", size=12.5, weight=500, fill=C["muted"]))
    out.append(pill(250, 548, 78, 24, "Selesai", C["okBg"], C["ok"], "checkCircle"))

    # Logout button
    out.append(button(16, 616, 328, 48, "Keluar dari Akun", C["surface"], C["text"], stroke=C["outline"]))

    out.append('</g>')
    return "\n".join(out)


SCREENS = [
    ("01-login-bpjs.svg", "01 — Login Akun BPJS", screen_01_login),
    ("02-beranda-home.svg", "02 — Beranda (Home)", screen_02_home),
    ("03-pilih-poli-jadwal.svg", "03 — Pilih Poli & Jadwal", screen_03_select),
    ("04-konfirmasi-antrean.svg", "04 — Konfirmasi Antrean", screen_04_confirm),
    ("05-tiket-live-queue.svg", "05 — Tiket & Live Queue", screen_05_ticket),
    ("06-riwayat-profil.svg", "06 — Riwayat & Profil", screen_06_profile),
]

# Combined 3x2 Artboard Showcase for FigCraft
BOARD_W = 1280
BOARD_H = 1820
board_parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{BOARD_W}" height="{BOARD_H}" viewBox="0 0 {BOARD_W} {BOARD_H}">',
    rect(0, 0, BOARD_W, BOARD_H, "#0F172A", lid="CanvasBackground"),
    txt(56, 52, "AntrePuskesmas — Android Material Design 3 (360×800dp)", size=24, weight=800, fill="#F8FAFC"),
    txt(56, 76, "6 Core Screens • High-Accessibility Public Healthcare Queuing System (Bahasa Indonesia)", size=14, weight=500, fill="#94A3B8"),
]

for idx, (fname, title, fn) in enumerate(SCREENS):
    inner = fn()
    svg_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="800" viewBox="0 0 360 800">\n'
        f'{inner}\n</svg>\n'
    )
    ET.fromstring(svg_doc)  # validate XML
    with open(os.path.join(OUT_DIR, fname), "w", encoding="utf-8") as f:
        f.write(svg_doc)

    row, col = divmod(idx, 3)
    ox = 56 + col * 404
    oy = 126 + row * 856
    board_parts.append(txt(ox, oy - 14, title, size=16, weight=700, fill="#5EEAD4"))
    board_parts.append(f'<g id="Artboard_{idx + 1}" transform="translate({ox},{oy})">{inner}</g>')

board_parts.append("</svg>\n")
board_svg = '<?xml version="1.0" encoding="UTF-8"?>\n' + "\n".join(board_parts)
ET.fromstring(board_svg)
with open(os.path.join(OUT_DIR, "00-all-6-screens-board.svg"), "w", encoding="utf-8") as f:
    f.write(board_svg)

print(f"Generated {len(SCREENS) + 1} validated FigCraft SVG files in {OUT_DIR}")
