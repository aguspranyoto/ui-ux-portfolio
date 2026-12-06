#!/usr/bin/env python3
"""Generate Medium (768x800) and Compact (390x800) editable SVG artboards for FigCraft."""
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

from generate_figcraft_svgs import (
    C, FONT, MONO, rect, txt, line, badge, btn,
    product_art, NAV_ICONS, BRAND_CUP_PATH, SEARCH_PATH, icon_path,
)

BASE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figcraft-svg")
MED_DIR = os.path.join(BASE_DIR, "medium")
CMP_DIR = os.path.join(BASE_DIR, "compact")
os.makedirs(MED_DIR, exist_ok=True)
os.makedirs(CMP_DIR, exist_ok=True)


# =========================================================================
# MEDIUM (768 x 800dp) — Navigation Rail + Adapted Panes
# =========================================================================
def chrome_medium(show_rail=True, active_nav="Kasir"):
    out = [
        rect(0, 0, 768, 800, C["surface"], lid="SurfaceBackground"),
        '<g id="AndroidStatusBar">',
        rect(0, 0, 768, 28, C["low"]),
        txt(16, 18, "08:15 • Min, 6 Des", size=12, weight=500, fill=C["onSurfaceVar"]),
        txt(752, 18, "Sinkron • Wi-Fi • 94%", size=12, weight=500, fill=C["onSurfaceVar"], anchor="end"),
        '</g>',
        '<g id="AndroidGestureBar">',
        rect(0, 782, 768, 18, C["low"]),
        rect(330, 789, 108, 4, C["outline"], rx=2),
        '</g>',
    ]
    if show_rail:
        out.append('<g id="NavigationRail">')
        out.append(rect(0, 28, 84, 754, C["low"]))
        out.append(line(84, 28, 84, 782, C["outlineVar"]))
        out.append(rect(18, 44, 48, 48, C["primary"], rx=14, lid="BrandLogo"))
        out.append(icon_path(BRAND_CUP_PATH, 31, 57, C["onPrimary"], scale=0.92))
        for name, y in [("Kasir", 116), ("Riwayat", 184), ("Produk", 252), ("Shift", 320)]:
            act = name == active_nav
            out.append(f'<g id="NavItem_{name}">')
            if act:
                out.append(rect(14, y, 56, 32, C["secondaryContainer"], rx=16))
            fill = C["onSecondaryContainer"] if act else C["onSurfaceVar"]
            out.append(icon_path(NAV_ICONS[name], 32, y + 6, fill, scale=0.84))
            out.append(txt(42, y + 48, name, size=12, weight=600 if act else 500,
                           fill=C["onSurface"] if act else C["onSurfaceVar"], anchor="middle"))
            out.append('</g>')
        out.append(rect(18, 716, 48, 48, C["primaryContainer"], rx=24, stroke=C["outlineVar"]))
        out.append(txt(42, 745, "RS", size=14, weight=700, fill=C["onPrimaryContainer"], anchor="middle"))
        out.append('</g>')
    return "\n".join(out)


def med_login():
    out = [chrome_medium(False)]
    out.append('<g id="MediumLoginCard">')
    out.append(rect(124, 52, 520, 706, C["lowest"], rx=24, stroke=C["outlineVar"]))
    out.append(rect(152, 76, 48, 48, C["primary"], rx=14))
    out.append(icon_path(BRAND_CUP_PATH, 165, 89, C["onPrimary"], scale=0.92))
    out.append(txt(214, 98, "Kopi Nusantara", size=20, weight=600))
    out.append(txt(214, 118, "Cabang Kemang • Shift Pagi (07:00 – 15:00)", size=13, fill=C["onSurfaceVar"]))

    out.append(txt(152, 156, "Kasir Bertugas & Modal Awal", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(rect(152, 168, 224, 54, C["primaryContainer"], rx=14, stroke=C["primary"]))
    out.append(txt(168, 192, "Rina Sari", size=14, weight=600, fill=C["onPrimaryContainer"]))
    out.append(txt(168, 210, "Kasir Senior", size=12, fill=C["onSurfaceVar"]))
    out.append(rect(390, 168, 226, 54, C["lowest"], rx=14, stroke=C["outline"]))
    out.append(txt(406, 188, "Modal Awal (Rp)", size=11, fill=C["onSurfaceVar"]))
    out.append(txt(406, 210, "500.000", size=15, weight=600))

    out.append(txt(384, 260, "Masukkan 6 Digit PIN Kasir", size=15, weight=600, anchor="middle"))
    for i in range(6):
        cx = 286 + i * 36
        filled = i < 4
        out.append(rect(cx, 276, 16, 16, C["primary"] if filled else "none", rx=8,
                        stroke=C["primary"] if filled else C["outline"], sw=2))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "Demo", "0", "Hapus"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 152 + col * 158
        ky = 324 + r * 74
        is_act = k in ("Demo", "Hapus")
        out.append(rect(kx, ky, 148, 62, C["container"] if is_act else C["low"], rx=16, stroke=C["outlineVar"]))
        out.append(txt(kx + 74, ky + 38, k, size=14 if is_act else 20, weight=600 if is_act else 500,
                       fill=C["onSurfaceVar"] if is_act else C["onSurface"], anchor="middle"))

    out.append(btn(152, 676, 464, 56, "Buka Shift & Masuk Kasir", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def med_pos():
    out = [chrome_medium(True, "Kasir")]
    # Main Pane (x: 84..468, w=384)
    out.append('<g id="PosMainPane">')
    out.append(rect(98, 42, 356, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 114, 56, C["onSurfaceVar"], scale=0.8))
    out.append(txt(142, 71, "Cari menu...", size=14, fill=C["onSurfaceVar"]))

    cx = 98
    for name, act, w in [("Semua", True, 76), ("Kopi", False, 66), ("Non-Kopi", False, 92), ("Makanan", False, 90)]:
        out.append(rect(cx, 102, w, 44, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + w / 2, 129, name, size=13, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))
        cx += w + 8

    prods = [
        ("Kopi Susu Gula Aren", "Rp 28.000", 2, None, "iced"),
        ("Americano Arabika", "Rp 24.000", 0, None, "coffee"),
        ("Matcha Oat Latte", "Rp 36.000", 1, ("Sisa 3", C["tertiaryContainer"], C["onTertiaryContainer"]), "tea"),
        ("Cokelat Signature", "Rp 32.000", 0, None, "iced"),
        ("Nasi Goreng Kampung", "Rp 42.000", 0, None, "food"),
        ("Butter Croissant", "Rp 25.000", 1, None, "pastry"),
    ]
    for i, (name, price, qty, tag, art) in enumerate(prods):
        r, col = divmod(i, 2)
        px = 98 + col * 182
        py = 160 + r * 198
        out.append(f'<g id="ProductCard_{i+1}">')
        out.append(rect(px, py, 174, 188, C["lowest"], rx=16,
                        stroke=C["primary"] if qty else C["outlineVar"], sw=2 if qty else 1))
        out.append(rect(px + 8, py + 8, 158, 92, C["container"], rx=10))
        out.append(product_art(art, px + 87, py + 54))
        if qty:
            out.append(rect(px + 136, py + 14, 26, 26, C["primary"], rx=13))
            out.append(txt(px + 149, py + 32, str(qty), size=12, weight=700, fill=C["onPrimary"], anchor="middle"))
        if tag:
            out.append(badge(px + 14, py + 70, tag[0], tag[1], tag[2], w=60, h=22))
        out.append(txt(px + 10, py + 122, name[:18], size=13, weight=600))
        out.append(txt(px + 10, py + 170, price, size=14, weight=700, fill=C["primary"]))
        out.append('</g>')
    out.append('</g>')

    # Supporting Pane: 300dp Cart (x: 468..768)
    out.append('<g id="OrderTicketPane">')
    out.append(rect(468, 28, 300, 754, C["lowest"]))
    out.append(line(468, 28, 468, 782, C["outlineVar"]))
    out.append(txt(484, 60, "#KSR-0148", size=17, weight=600))
    out.append(rect(672, 40, 80, 38, C["low"], rx=10, stroke=C["outlineVar"]))
    out.append(txt(712, 64, "Meja 04", size=12, weight=500, anchor="middle"))

    out.append(rect(484, 90, 268, 44, C["lowest"], rx=22, stroke=C["outline"]))
    out.append(rect(485, 91, 133, 42, C["secondaryContainer"], rx=21))
    out.append(txt(551, 117, "Dine-In", size=13, weight=600, fill=C["onSecondaryContainer"], anchor="middle"))
    out.append(txt(685, 117, "Takeaway", size=13, weight=500, anchor="middle"))
    out.append(line(468, 148, 768, 148, C["outlineVar"]))

    for i, (name, mod, price, qty) in enumerate([
        ("Kopi Susu Gula Aren", "Es • Regular", "Rp 56.000", "2"),
        ("Butter Croissant", "Dipanaskan", "Rp 25.000", "1"),
        ("Matcha Oat Latte", "Es • Large", "Rp 42.000", "1"),
    ]):
        cy = 162 + i * 108
        out.append(rect(482, cy, 272, 96, C["low"], rx=12))
        out.append(txt(494, cy + 24, name, size=13, weight=600))
        out.append(txt(494, cy + 42, mod, size=12, fill=C["onSurfaceVar"]))
        out.append(txt(742, cy + 24, price, size=13, weight=700, anchor="end"))
        out.append(rect(632, cy + 50, 36, 34, C["lowest"], rx=8, stroke=C["outlineVar"]))
        out.append(txt(650, cy + 73, "−", size=16, weight=600, anchor="middle"))
        out.append(txt(684, cy + 72, qty, size=13, weight=600, anchor="middle"))
        out.append(rect(700, cy + 50, 36, 34, C["lowest"], rx=8, stroke=C["outlineVar"]))
        out.append(txt(718, cy + 73, "+", size=16, weight=600, anchor="middle"))

    out.append(line(468, 566, 768, 566, C["outlineVar"]))
    out.append(txt(484, 598, "Subtotal", size=13, fill=C["onSurfaceVar"]))
    out.append(txt(752, 598, "Rp 123.000", size=13, fill=C["onSurfaceVar"], anchor="end"))
    out.append(txt(484, 624, "PB1 (10%)", size=13, fill=C["onSurfaceVar"]))
    out.append(txt(752, 624, "Rp 12.300", size=13, fill=C["onSurfaceVar"], anchor="end"))
    out.append(line(484, 640, 752, 640, C["outlineVar"], dash="4 4"))
    out.append(txt(484, 668, "Total", size=17, weight=700))
    out.append(txt(752, 668, "Rp 135.300", size=17, weight=700, anchor="end"))
    out.append(btn(484, 704, 268, 56, "Bayar Rp 135.300", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def med_checkout():
    out = [chrome_medium(True, "Kasir")]
    out.append('<g id="MediumCheckout">')
    out.append(txt(106, 68, "←  Pembayaran", size=20, weight=600))
    out.append(txt(136, 88, "#KSR-0148 • Dine-In • Meja 04", size=13, fill=C["onSurfaceVar"]))

    out.append(rect(106, 104, 640, 74, C["primaryContainer"], rx=16))
    out.append(txt(126, 128, "Total Tagihan", size=12, weight=500, fill=C["onPrimaryContainer"]))
    out.append(txt(126, 162, "Rp 135.300", size=26, weight=700, fill=C["onPrimaryContainer"]))
    out.append(badge(656, 128, "4 item", C["lowest"], C["onSurfaceVar"], w=72, h=26))

    methods = [("Tunai", True), ("QRIS", False), ("Kartu EDC", False), ("Split Bill", False)]
    for i, (m, act) in enumerate(methods):
        mx = 106 + i * 163
        out.append(rect(mx, 192, 151, 52, C["secondaryContainer"] if act else C["lowest"], rx=14,
                        stroke=C["primary"] if act else C["outlineVar"], sw=2 if act else 1))
        out.append(txt(mx + 75, 223, m, size=13, weight=600,
                       fill=C["onSecondaryContainer"] if act else C["onSurface"], anchor="middle"))

    out.append(rect(106, 258, 640, 326, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(rect(124, 274, 294, 66, C["low"], rx=12))
    out.append(txt(138, 296, "Uang Diterima", size=12, fill=C["onSurfaceVar"]))
    out.append(txt(138, 324, "Rp 150.000", size=20, weight=700))
    out.append(rect(434, 274, 294, 66, C["low"], rx=12))
    out.append(txt(448, 296, "Kembalian", size=12, fill=C["onSurfaceVar"]))
    out.append(txt(448, 324, "Rp 14.700", size=20, weight=700, fill=C["primary"]))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "000"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 124 + col * 204
        ky = 356 + r * 54
        out.append(rect(kx, ky, 194, 46, C["container"] if k == "C" else C["low"], rx=12, stroke=C["outlineVar"]))
        out.append(txt(kx + 97, ky + 29, k, size=16, weight=500, anchor="middle"))

    # Compact receipt bar + CTA
    out.append(rect(106, 600, 640, 86, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(126, 628, "Ringkasan Struk • KOPI NUSANTARA KEMANG", size=13, weight=600, font=MONO))
    out.append(txt(126, 650, "2x Kopi Susu, 1x Croissant, 1x Matcha • PB1 Rp 12.300", size=12, fill=C["onSurfaceVar"], font=MONO))
    out.append(txt(126, 672, "Tunai Rp 150.000 • Kembalian Rp 14.700", size=12, weight=600, fill=C["primary"], font=MONO))

    out.append(btn(106, 704, 640, 56, "Selesaikan & Cetak Struk", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def med_history():
    out = [chrome_medium(True, "Riwayat")]
    # List Pane (x: 84..394, w=310)
    out.append('<g id="MediumHistoryList">')
    out.append(line(394, 28, 394, 782, C["outlineVar"]))
    out.append(txt(100, 66, "Riwayat", size=20, weight=600))
    out.append(rect(100, 82, 278, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 116, 96, C["onSurfaceVar"], scale=0.8))
    out.append(txt(144, 111, "Cari pesanan...", size=14, fill=C["onSurfaceVar"]))

    for i, (tid, meta, tot, st, bg, fg, sel) in enumerate([
        ("#KSR-0147", "08:08 • QRIS", "Rp 97.900", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], True),
        ("#KSR-0146", "07:54 • Tunai", "Rp 184.800", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0145", "07:39 • QRIS", "Rp 81.400", "Pending", C["tertiaryContainer"], C["onTertiaryContainer"], False),
        ("#KSR-0144", "07:22 • Tunai", "Rp 158.400", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0143", "07:10 • Kartu", "Rp 39.600", "Batal", C["errorContainer"], C["onErrorContainer"], False),
    ]):
        ty = 148 + i * 94
        out.append(rect(100, ty, 278, 82, C["secondaryContainer"] if sel else C["lowest"], rx=14,
                        stroke=C["primary"] if sel else C["outlineVar"]))
        out.append(txt(114, ty + 28, tid, size=14, weight=700))
        out.append(badge(296, ty + 12, st, bg, fg, w=70, h=24))
        out.append(txt(114, ty + 62, meta, size=12, fill=C["onSurfaceVar"]))
        out.append(txt(364, ty + 62, tot, size=13, weight=700, anchor="end"))
    out.append('</g>')

    # Detail Pane (x: 394..768)
    out.append('<g id="MediumHistoryDetail">')
    out.append(txt(414, 68, "Pesanan #KSR-0147", size=19, weight=600))
    out.append(txt(414, 88, "08:08 • Rina Sari • Meja 02", size=12, fill=C["onSurfaceVar"]))
    out.append(badge(680, 50, "Lunas", C["primaryContainer"], C["onPrimaryContainer"], w=68, h=24))
    out.append(rect(414, 112, 334, 240, C["lowest"], rx=16, stroke=C["outlineVar"]))
    for i, (k, v, b) in enumerate([
        ("2x Caffe Latte", "Rp 64.000", False),
        ("1x Butter Croissant", "Rp 25.000", False),
        ("Subtotal", "Rp 89.000", False),
        ("PB1 (10%)", "Rp 8.900", False),
        ("Total (QRIS)", "Rp 97.900", True),
    ]):
        iy = 148 + i * 38
        out.append(txt(430, iy, k, size=15 if b else 13, weight=700 if b else 400))
        out.append(txt(732, iy, v, size=15 if b else 13, weight=700 if b else 500, anchor="end"))

    out.append(btn(414, 372, 162, 48, "Cetak Ulang", C["secondaryContainer"], C["onSecondaryContainer"]))
    out.append(btn(586, 372, 162, 48, "Batalkan", C["lowest"], C["error"], stroke=C["error"]))
    out.append('</g>')
    return "\n".join(out)


def med_products():
    out = [chrome_medium(True, "Produk")]
    out.append('<g id="MediumProducts">')
    out.append(txt(106, 68, "Manajemen Produk & Stok", size=20, weight=600))
    out.append(btn(592, 44, 154, 48, "+ Tambah", C["primary"], C["onPrimary"]))
    out.append(rect(106, 104, 640, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 122, 118, C["onSurfaceVar"], scale=0.8))
    out.append(txt(150, 133, "Cari produk atau kategori...", size=14, fill=C["onSurfaceVar"]))

    for i, (name, meta, st, bg, fg, avail, qty) in enumerate([
        ("Kopi Susu Gula Aren", "Kopi • Rp 28.000", "Stok 24", C["high"], C["onSurfaceVar"], True, 24),
        ("Americano Arabika", "Kopi • Rp 24.000", "Stok 30", C["high"], C["onSurfaceVar"], True, 30),
        ("Matcha Oat Latte", "Non-Kopi • Rp 36.000", "Menipis (3)", C["tertiaryContainer"], C["onTertiaryContainer"], True, 3),
        ("Pain au Chocolat", "Pastry • Rp 29.000", "Habis", C["errorContainer"], C["onErrorContainer"], False, 0),
    ]):
        cy = 168 + i * 144
        out.append(rect(106, cy, 640, 130, C["lowest"], rx=16, stroke=C["outlineVar"]))
        out.append(txt(124, cy + 32, name, size=15, weight=600))
        out.append(txt(124, cy + 52, meta, size=13, fill=C["onSurfaceVar"]))
        out.append(badge(628, cy + 16, st, bg, fg, w=100, h=26))
        out.append(line(124, cy + 70, 728, cy + 70, C["outlineVar"]))
        out.append(rect(124, cy + 82, 44, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(146, cy + 106, "−", size=18, weight=600, anchor="middle"))
        out.append(txt(186, cy + 105, str(qty), size=14, weight=600, anchor="middle"))
        out.append(rect(204, cy + 82, 44, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(226, cy + 106, "+", size=18, weight=600, anchor="middle"))
        out.append(txt(658, cy + 105, "Tersedia" if avail else "Nonaktif", size=13, fill=C["onSurfaceVar"], anchor="end"))
        out.append(rect(676, cy + 84, 52, 32, C["primary"] if avail else C["high"], rx=16,
                        stroke=C["primary"] if avail else C["outline"], sw=2))
        out.append(rect(700 if avail else 683, cy + (89 if avail else 92), 22 if avail else 16, 22 if avail else 16,
                        C["onPrimary"] if avail else C["outline"], rx=11))
    out.append('</g>')
    return "\n".join(out)


def med_shift():
    out = [chrome_medium(True, "Shift")]
    out.append('<g id="MediumShift">')
    out.append(txt(106, 68, "Ringkasan & Tutup Shift", size=20, weight=600))
    out.append(txt(106, 88, "Shift Pagi • Rina Sari • 07:00 – 15:00", size=13, fill=C["onSurfaceVar"]))
    out.append(badge(650, 50, "Shift Aktif", C["primaryContainer"], C["onPrimaryContainer"], w=96, h=28))

    out.append(rect(106, 110, 640, 276, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(126, 140, "Ringkasan Keuangan Shift", size=13, weight=500, fill=C["onSurfaceVar"]))
    for i, (k, v, st) in enumerate([
        ("Modal Awal Laci", "Rp 500.000", False),
        ("Penjualan Tunai (2 trx)", "Rp 343.200", False),
        ("Penjualan QRIS (1 trx)", "Rp 97.900", False),
        ("Total Penjualan Kotor", "Rp 441.100", False),
        ("Ekspektasi Tunai di Laci", "Rp 843.200", True),
    ]):
        fy = 176 + i * 40
        if st:
            out.append(line(126, fy - 22, 726, fy - 22, C["outlineVar"]))
        out.append(txt(126, fy, k, size=16 if st else 14, weight=700 if st else 400))
        out.append(txt(726, fy, v, size=16 if st else 14, weight=700 if st else 500,
                       fill=C["primary"] if st else C["onSurface"], anchor="end"))

    out.append(rect(106, 404, 640, 286, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(126, 434, "Rekonsiliasi Laci Kas", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(txt(126, 466, "Hitung Uang Tunai Aktual di Laci (Rp)", size=13, fill=C["onSurfaceVar"]))
    out.append(rect(126, 478, 600, 52, C["lowest"], rx=12, stroke=C["outline"]))
    out.append(txt(144, 510, "845.000", size=16, weight=600))
    out.append(badge(126, 548, "Kas Lebih Rp 1.800 dari ekspektasi", C["tertiaryContainer"], C["onTertiaryContainer"], w=264, h=28))
    out.append(btn(126, 606, 600, 56, "Tutup Shift & Cetak Laporan", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


# =========================================================================
# COMPACT (390 x 800dp) — Bottom Navigation Bar + Single Pane
# =========================================================================
def chrome_compact(show_nav=True, active_nav="Kasir"):
    out = [
        rect(0, 0, 390, 800, C["surface"], lid="SurfaceBackground"),
        '<g id="AndroidStatusBar">',
        rect(0, 0, 390, 28, C["low"]),
        txt(16, 18, "08:15", size=12, weight=600, fill=C["onSurfaceVar"]),
        txt(374, 18, "Wi-Fi • 94%", size=12, weight=500, fill=C["onSurfaceVar"], anchor="end"),
        '</g>',
        '<g id="AndroidGestureBar">',
        rect(0, 782, 390, 18, C["low"]),
        rect(141, 789, 108, 4, C["outline"], rx=2),
        '</g>',
    ]
    if show_nav:
        out.append('<g id="BottomNavigationBar">')
        out.append(rect(0, 710, 390, 72, C["low"]))
        out.append(line(0, 710, 390, 710, C["outlineVar"]))
        items = ["Kasir", "Riwayat", "Produk", "Shift"]
        for i, name in enumerate(items):
            cx = 48 + i * 97
            act = name == active_nav
            out.append(f'<g id="BottomNav_{name}">')
            if act:
                out.append(rect(cx - 28, 720, 56, 30, C["secondaryContainer"], rx=15))
            fill = C["onSecondaryContainer"] if act else C["onSurfaceVar"]
            out.append(icon_path(NAV_ICONS[name], cx - 10, 725, fill, scale=0.82))
            out.append(txt(cx, 768, name, size=12, weight=600 if act else 500,
                           fill=C["onSurface"] if act else C["onSurfaceVar"], anchor="middle"))
            out.append('</g>')
        out.append('</g>')
    return "\n".join(out)


def cmp_login():
    out = [chrome_compact(False)]
    out.append('<g id="CompactLogin">')
    out.append(rect(16, 44, 358, 722, C["lowest"], rx=22, stroke=C["outlineVar"]))
    out.append(rect(34, 64, 44, 44, C["primary"], rx=12))
    out.append(icon_path(BRAND_CUP_PATH, 45, 75, C["onPrimary"], scale=0.88))
    out.append(txt(90, 84, "Kopi Nusantara", size=18, weight=600))
    out.append(txt(90, 102, "Cabang Kemang • Shift Pagi", size=12, fill=C["onSurfaceVar"]))

    out.append(rect(34, 126, 322, 54, C["primaryContainer"], rx=14, stroke=C["primary"]))
    out.append(txt(50, 150, "Kasir: Rina Sari", size=14, weight=600, fill=C["onPrimaryContainer"]))
    out.append(txt(50, 168, "Modal Awal: Rp 500.000", size=12, fill=C["onSurfaceVar"]))

    out.append(txt(195, 214, "Masukkan PIN Kasir", size=15, weight=600, anchor="middle"))
    for i in range(6):
        cx = 105 + i * 34
        filled = i < 4
        out.append(rect(cx, 230, 14, 14, C["primary"] if filled else "none", rx=7,
                        stroke=C["primary"] if filled else C["outline"], sw=2))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "Demo", "0", "Hapus"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 34 + col * 110
        ky = 276 + r * 72
        is_act = k in ("Demo", "Hapus")
        out.append(rect(kx, ky, 102, 60, C["container"] if is_act else C["low"], rx=14, stroke=C["outlineVar"]))
        out.append(txt(kx + 51, ky + 37, k, size=13 if is_act else 19, weight=600 if is_act else 500,
                       fill=C["onSurfaceVar"] if is_act else C["onSurface"], anchor="middle"))

    out.append(btn(34, 686, 322, 56, "Buka Shift & Masuk Kasir", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def cmp_pos():
    out = [chrome_compact(True, "Kasir")]
    out.append('<g id="CompactPos">')
    out.append(rect(14, 40, 362, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 30, 54, C["onSurfaceVar"], scale=0.8))
    out.append(txt(58, 69, "Cari menu...", size=14, fill=C["onSurfaceVar"]))

    cx = 14
    for name, act, w in [("Semua", True, 74), ("Kopi", False, 64), ("Non-Kopi", False, 88), ("Makanan", False, 88)]:
        out.append(rect(cx, 98, w, 42, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + w / 2, 124, name, size=13, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))
        cx += w + 8

    prods = [
        ("Kopi Susu Gula Aren", "Rp 28.000", 2, "iced"),
        ("Americano Arabika", "Rp 24.000", 0, "coffee"),
        ("Matcha Oat Latte", "Rp 36.000", 1, "tea"),
        ("Cokelat Signature", "Rp 32.000", 0, "iced"),
        ("Nasi Goreng Kampung", "Rp 42.000", 0, "food"),
        ("Butter Croissant", "Rp 25.000", 1, "pastry"),
    ]
    for i, (name, price, qty, art) in enumerate(prods):
        r, col = divmod(i, 2)
        px = 14 + col * 185
        py = 152 + r * 160
        out.append(rect(px, py, 177, 152, C["lowest"], rx=14,
                        stroke=C["primary"] if qty else C["outlineVar"], sw=2 if qty else 1))
        out.append(rect(px + 8, py + 8, 161, 74, C["container"], rx=8))
        out.append(product_art(art, px + 88, py + 45))
        if qty:
            out.append(rect(px + 138, py + 12, 24, 24, C["primary"], rx=12))
            out.append(txt(px + 150, py + 29, str(qty), size=12, weight=700, fill=C["onPrimary"], anchor="middle"))
        out.append(txt(px + 10, py + 104, name[:18], size=13, weight=600))
        out.append(txt(px + 10, py + 136, price, size=13, weight=700, fill=C["primary"]))

    # Sticky Cart Bar above Bottom Nav
    out.append(rect(0, 636, 390, 74, C["lowest"]))
    out.append(line(0, 636, 390, 636, C["outlineVar"]))
    out.append(rect(14, 645, 362, 56, C["primary"], rx=28))
    out.append(txt(34, 678, "4 item", size=14, weight=600, fill=C["onPrimary"]))
    out.append(txt(356, 678, "Keranjang • Rp 135.300", size=14, weight=700, fill=C["onPrimary"], anchor="end"))
    out.append('</g>')
    return "\n".join(out)


def cmp_checkout():
    out = [chrome_compact(True, "Kasir")]
    out.append('<g id="CompactCheckout">')
    out.append(txt(16, 64, "←  Pembayaran", size=19, weight=600))
    out.append(txt(46, 82, "#KSR-0148 • Meja 04", size=12, fill=C["onSurfaceVar"]))

    out.append(rect(16, 96, 358, 72, C["primaryContainer"], rx=16))
    out.append(txt(32, 120, "Total Tagihan (4 item)", size=12, fill=C["onPrimaryContainer"]))
    out.append(txt(32, 152, "Rp 135.300", size=24, weight=700, fill=C["onPrimaryContainer"]))

    for i, (m, act) in enumerate([("Tunai", True), ("QRIS", False), ("Kartu EDC", False), ("Split Bill", False)]):
        r, col = divmod(i, 2)
        mx = 16 + col * 183
        my = 180 + r * 54
        out.append(rect(mx, my, 175, 46, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=C["primary"] if act else C["outlineVar"], sw=2 if act else 1))
        out.append(txt(mx + 87, my + 28, m, size=13, weight=600,
                       fill=C["onSecondaryContainer"] if act else C["onSurface"], anchor="middle"))

    out.append(rect(16, 298, 358, 62, C["lowest"], rx=14, stroke=C["outlineVar"]))
    out.append(txt(30, 320, "Diterima: Rp 150.000", size=13, weight=600))
    out.append(txt(30, 344, "Kembalian: Rp 14.700", size=14, weight=700, fill=C["primary"]))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "000"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 16 + col * 122
        ky = 374 + r * 58
        out.append(rect(kx, ky, 114, 50, C["container"] if k == "C" else C["lowest"], rx=12, stroke=C["outlineVar"]))
        out.append(txt(kx + 57, ky + 31, k, size=16, weight=500, anchor="middle"))

    out.append(btn(16, 636, 358, 56, "Selesaikan & Cetak Struk", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def cmp_history():
    out = [chrome_compact(True, "Riwayat")]
    out.append('<g id="CompactHistory">')
    out.append(txt(16, 62, "Riwayat Transaksi", size=19, weight=600))
    out.append(rect(16, 76, 358, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 32, 90, C["onSurfaceVar"], scale=0.8))
    out.append(txt(60, 105, "Cari nomor pesanan...", size=14, fill=C["onSurfaceVar"]))

    for i, (st, act) in enumerate([("Semua", True), ("Lunas", False), ("Pending", False), ("Batal", False)]):
        cx = 16 + i * 91
        out.append(rect(cx, 134, 83, 40, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + 41, 159, st, size=12, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))

    for i, (tid, meta, tot, st, bg, fg, sel) in enumerate([
        ("#KSR-0147", "08:08 • QRIS • Meja 02", "Rp 97.900", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], True),
        ("#KSR-0146", "07:54 • Tunai • Takeaway", "Rp 184.800", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0145", "07:39 • QRIS • Meja 06", "Rp 81.400", "Pending", C["tertiaryContainer"], C["onTertiaryContainer"], False),
        ("#KSR-0144", "07:22 • Tunai • Takeaway", "Rp 158.400", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0143", "07:10 • Kartu • Takeaway", "Rp 39.600", "Batal", C["errorContainer"], C["onErrorContainer"], False),
    ]):
        ty = 188 + i * 96
        out.append(rect(16, ty, 358, 84, C["secondaryContainer"] if sel else C["lowest"], rx=14,
                        stroke=C["primary"] if sel else C["outlineVar"]))
        out.append(txt(30, ty + 30, tid, size=14, weight=700))
        out.append(badge(292, ty + 14, st, bg, fg, w=68, h=24))
        out.append(txt(30, ty + 64, meta, size=12, fill=C["onSurfaceVar"]))
        out.append(txt(360, ty + 64, tot, size=14, weight=700, anchor="end"))
    out.append('</g>')
    return "\n".join(out)


def cmp_products():
    out = [chrome_compact(True, "Produk")]
    out.append('<g id="CompactProducts">')
    out.append(txt(16, 62, "Produk & Stok", size=19, weight=600))
    out.append(btn(256, 38, 118, 44, "+ Tambah", C["primary"], C["onPrimary"]))
    out.append(rect(16, 94, 358, 48, C["container"], rx=24))
    out.append(icon_path(SEARCH_PATH, 32, 108, C["onSurfaceVar"], scale=0.8))
    out.append(txt(60, 123, "Cari produk...", size=14, fill=C["onSurfaceVar"]))

    for i, (name, meta, st, bg, fg, avail, qty) in enumerate([
        ("Kopi Susu Gula Aren", "Kopi • Rp 28.000", "Stok 24", C["high"], C["onSurfaceVar"], True, 24),
        ("Matcha Oat Latte", "Non-Kopi • Rp 36.000", "Menipis (3)", C["tertiaryContainer"], C["onTertiaryContainer"], True, 3),
        ("Chicken Katsu Curry", "Makanan • Rp 48.000", "Menipis (2)", C["tertiaryContainer"], C["onTertiaryContainer"], True, 2),
        ("Pain au Chocolat", "Pastry • Rp 29.000", "Habis", C["errorContainer"], C["onErrorContainer"], False, 0),
    ]):
        cy = 156 + i * 134
        out.append(rect(16, cy, 358, 122, C["lowest"], rx=14, stroke=C["outlineVar"]))
        out.append(txt(30, cy + 28, name, size=14, weight=600))
        out.append(txt(30, cy + 48, meta, size=12, fill=C["onSurfaceVar"]))
        out.append(badge(266, cy + 14, st, bg, fg, w=94, h=24))
        out.append(line(30, cy + 64, 360, cy + 64, C["outlineVar"]))
        out.append(rect(30, cy + 74, 42, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(51, cy + 98, "−", size=18, weight=600, anchor="middle"))
        out.append(txt(88, cy + 97, str(qty), size=14, weight=600, anchor="middle"))
        out.append(rect(104, cy + 74, 42, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(125, cy + 98, "+", size=18, weight=600, anchor="middle"))
        out.append(rect(308, cy + 76, 52, 32, C["primary"] if avail else C["high"], rx=16,
                        stroke=C["primary"] if avail else C["outline"], sw=2))
        out.append(rect(332 if avail else 315, cy + (81 if avail else 84), 22 if avail else 16, 22 if avail else 16,
                        C["onPrimary"] if avail else C["outline"], rx=11))
    out.append('</g>')
    return "\n".join(out)


def cmp_shift():
    out = [chrome_compact(True, "Shift")]
    out.append('<g id="CompactShift">')
    out.append(txt(16, 62, "Ringkasan Shift", size=19, weight=600))
    out.append(txt(16, 82, "Shift Pagi • Rina Sari", size=12, fill=C["onSurfaceVar"]))
    out.append(badge(290, 44, "Aktif", C["primaryContainer"], C["onPrimaryContainer"], w=84, h=26))

    out.append(rect(16, 100, 358, 250, C["lowest"], rx=16, stroke=C["outlineVar"]))
    for i, (k, v, st) in enumerate([
        ("Modal Awal Laci", "Rp 500.000", False),
        ("Penjualan Tunai", "Rp 343.200", False),
        ("Penjualan QRIS", "Rp 97.900", False),
        ("Total Penjualan", "Rp 441.100", False),
        ("Ekspektasi Laci", "Rp 843.200", True),
    ]):
        fy = 136 + i * 44
        if st:
            out.append(line(32, fy - 24, 358, fy - 24, C["outlineVar"]))
        out.append(txt(32, fy, k, size=15 if st else 13, weight=700 if st else 400))
        out.append(txt(358, fy, v, size=15 if st else 13, weight=700 if st else 500,
                       fill=C["primary"] if st else C["onSurface"], anchor="end"))

    out.append(rect(16, 368, 358, 260, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(32, 398, "Uang Tunai Aktual di Laci (Rp)", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(rect(32, 412, 326, 52, C["lowest"], rx=12, stroke=C["outline"]))
    out.append(txt(48, 444, "845.000", size=16, weight=600))
    out.append(badge(32, 480, "Kas Lebih Rp 1.800", C["tertiaryContainer"], C["onTertiaryContainer"], w=176, h=28))
    out.append(btn(32, 548, 326, 56, "Tutup Shift & Cetak Laporan", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def write_set(out_dir, board_name, w, h, cols, pages):
    gap_x, gap_y = 60, 100
    rows = (len(pages) + cols - 1) // cols
    bw = 60 + cols * (w + gap_x)
    bh = 90 + rows * (h + gap_y)
    board = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="{bh}" viewBox="0 0 {bw} {bh}">',
        rect(0, 0, bw, bh, "#141817", lid="CanvasBackground"),
    ]
    for idx, (fname, title, fn) in enumerate(pages):
        inner = fn()
        doc = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'{inner}\n</svg>\n'
        )
        ET.fromstring(doc)
        with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
            f.write(doc)
        r, c = divmod(idx, cols)
        ox = 60 + c * (w + gap_x)
        oy = 90 + r * (h + gap_y)
        board.append(txt(ox, oy - 22, title, size=20 if w >= 700 else 16, weight=600, fill="#E3E9E6"))
        board.append(f'<g id="Artboard_{idx+1}" transform="translate({ox},{oy})">{inner}</g>')

    board.append("</svg>\n")
    board_doc = '<?xml version="1.0" encoding="UTF-8"?>\n' + "\n".join(board)
    ET.fromstring(board_doc)
    with open(os.path.join(BASE_DIR, board_name), "w", encoding="utf-8") as f:
        f.write(board_doc)


MED_PAGES = [
    ("01-login-shift.svg", "Medium 768dp — 01 Login Shift", med_login),
    ("02-kasir-pos.svg", "Medium 768dp — 02 Kasir POS", med_pos),
    ("03-pembayaran-struk.svg", "Medium 768dp — 03 Pembayaran", med_checkout),
    ("04-riwayat-transaksi.svg", "Medium 768dp — 04 Riwayat", med_history),
    ("05-produk-stok.svg", "Medium 768dp — 05 Produk & Stok", med_products),
    ("06-ringkasan-shift.svg", "Medium 768dp — 06 Shift", med_shift),
]

CMP_PAGES = [
    ("01-login-shift.svg", "Compact 390dp — 01 Login", cmp_login),
    ("02-kasir-pos.svg", "Compact 390dp — 02 Kasir POS", cmp_pos),
    ("03-pembayaran-struk.svg", "Compact 390dp — 03 Pembayaran", cmp_checkout),
    ("04-riwayat-transaksi.svg", "Compact 390dp — 04 Riwayat", cmp_history),
    ("05-produk-stok.svg", "Compact 390dp — 05 Produk", cmp_products),
    ("06-ringkasan-shift.svg", "Compact 390dp — 06 Shift", cmp_shift),
]

write_set(MED_DIR, "00-medium-all-6-pages.svg", 768, 800, 3, MED_PAGES)
write_set(CMP_DIR, "00-compact-all-6-pages.svg", 390, 800, 6, CMP_PAGES)
print("Generated Medium (768dp) and Compact (390dp) editable FigCraft SVGs successfully.")
