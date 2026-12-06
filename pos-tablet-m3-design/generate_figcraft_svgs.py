#!/usr/bin/env python3
"""Generate clean, layered, editable SVG artboards (1280x800) for FigCraft import."""
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figcraft-svg")
os.makedirs(OUT_DIR, exist_ok=True)

# Material Design 3 Light Tokens
C = {
    "primary": "#006B5B",
    "onPrimary": "#FFFFFF",
    "primaryContainer": "#9CF4DE",
    "onPrimaryContainer": "#00201A",
    "secondary": "#4A635D",
    "secondaryContainer": "#CCE8E0",
    "onSecondaryContainer": "#06201B",
    "tertiaryContainer": "#FFDEA6",
    "onTertiaryContainer": "#271900",
    "error": "#BA1A1A",
    "errorContainer": "#FFDAD6",
    "onErrorContainer": "#410002",
    "surface": "#F7FAF8",
    "lowest": "#FFFFFF",
    "low": "#F1F5F3",
    "container": "#EBF0EE",
    "high": "#E5EBE8",
    "onSurface": "#171D1B",
    "onSurfaceVar": "#3F4946",
    "outline": "#6F7976",
    "outlineVar": "#BFC9C5",
}

FONT = "Roboto, -apple-system, Helvetica, Arial, sans-serif"
MONO = "Roboto Mono, Menlo, monospace"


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


def txt(x, y, text, size=14, weight=400, fill=C["onSurface"], anchor="start", font=FONT, lid=None):
    attrs = [
        f'x="{x}"', f'y="{y}"',
        f'font-family="{font}"', f'font-size="{size}"', f'font-weight="{weight}"',
        f'fill="{fill}"', f'text-anchor="{anchor}"'
    ]
    if lid:
        attrs.append(f'id="{escape(lid)}"')
    return f'<text {" ".join(attrs)}>{escape(str(text))}</text>'


def line(x1, y1, x2, y2, stroke=C["outlineVar"], sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def badge(x, y, label, bg, fg, w=88, h=26):
    return (
        f'<g id="Badge_{escape(label)}">'
        + rect(x, y, w, h, bg, rx=13)
        + txt(x + w / 2, y + 17, label, size=12, weight=600, fill=fg, anchor="middle")
        + '</g>'
    )


def btn(x, y, w, h, label, bg, fg, stroke=None, rx=None):
    r = rx if rx is not None else h // 2
    return (
        f'<g id="Button_{escape(label[:20])}">'
        + rect(x, y, w, h, bg, rx=r, stroke=stroke, sw=1 if stroke else 0)
        + txt(x + w / 2, y + h / 2 + 5, label, size=14, weight=600, fill=fg, anchor="middle")
        + '</g>'
    )


def product_art(kind, cx, cy):
    """Crisp editable vector illustration centered around (cx, cy) inside product thumbnail."""
    ox, oy = cx - 32, cy - 32
    if kind == "iced":
        return (
            f'<g id="Art_IcedDrink" transform="translate({ox},{oy})">'
            '<path d="M19 18h26l-3.5 34H22.5L19 18z" fill="#7D5700" fill-opacity="0.16" stroke="#7D5700" stroke-width="2.4" stroke-linejoin="round"/>'
            '<path d="M21 32h22l-2 20H23l-2-20z" fill="#7D5700" fill-opacity="0.28"/>'
            '<path d="M16 18h32" stroke="#7D5700" stroke-width="2.6" stroke-linecap="round"/>'
            '<path d="M35 18l5-10" stroke="#006B5B" stroke-width="2.6" stroke-linecap="round"/>'
            '<rect x="24" y="24" width="7" height="7" rx="1.5" fill="#FFFFFF" fill-opacity="0.7" stroke="#7D5700" stroke-width="1.8"/>'
            '<rect x="33" y="29" width="7" height="7" rx="1.5" fill="#FFFFFF" fill-opacity="0.7" stroke="#7D5700" stroke-width="1.8"/>'
            '</g>'
        )
    if kind == "coffee":
        return (
            f'<g id="Art_HotCoffee" transform="translate({ox},{oy})">'
            '<rect x="15" y="20" width="28" height="28" rx="6" fill="#006B5B" fill-opacity="0.16" stroke="#006B5B" stroke-width="2.4"/>'
            '<path d="M43 25h5a5 5 0 0 1 0 10h-5" fill="none" stroke="#006B5B" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M22 12c0 3 2 3 2 5M29 10c0 3 2 3 2 5M36 12c0 3 2 3 2 5" fill="none" stroke="#4A635D" stroke-width="2.2" stroke-linecap="round"/>'
            '<line x1="12" y1="52" x2="46" y2="52" stroke="#006B5B" stroke-width="2.4" stroke-linecap="round"/>'
            '</g>'
        )
    if kind == "tea":
        return (
            f'<g id="Art_MatchaTea" transform="translate({ox},{oy})">'
            '<path d="M18 20h28l-3 30a4 4 0 0 1-4 3.5H25a4 4 0 0 1-4-3.5L18 20z" fill="#006B5B" fill-opacity="0.18" stroke="#006B5B" stroke-width="2.4"/>'
            '<path d="M32 30c-6 0-9 4-9 8 6 0 9-4 9-8zm0 0c6 0 9 4 9 8-6 0-9-4-9-8z" fill="#006B5B" fill-opacity="0.4" stroke="#006B5B" stroke-width="2"/>'
            '<path d="M16 20h32" stroke="#006B5B" stroke-width="2.4" stroke-linecap="round"/>'
            '</g>'
        )
    if kind == "food":
        return (
            f'<g id="Art_FoodPlate" transform="translate({ox},{oy})">'
            '<ellipse cx="32" cy="42" rx="23" ry="10" fill="#7D5700" fill-opacity="0.16" stroke="#7D5700" stroke-width="2.4"/>'
            '<path d="M17 39c3-11 27-11 30 0" fill="#FFDEA6" fill-opacity="0.55" stroke="#7D5700" stroke-width="2.4" stroke-linecap="round"/>'
            '<circle cx="27" cy="35" r="2.8" fill="#006B5B"/>'
            '<circle cx="36" cy="34" r="2.8" fill="#BA1A1A"/>'
            '<circle cx="32" cy="39" r="2.2" fill="#006B5B"/>'
            '</g>'
        )
    # pastry
    return (
        f'<g id="Art_Pastry" transform="translate({ox},{oy})">'
        '<path d="M10 41c4-14 14-20 22-20s18 6 22 20c-6 4-14 6-22 6s-16-2-22-6z" fill="#7D5700" fill-opacity="0.22" stroke="#7D5700" stroke-width="2.4" stroke-linejoin="round"/>'
        '<path d="M24 23l-3 22M40 23l3 22M32 21v26" fill="none" stroke="#7D5700" stroke-width="2" stroke-linecap="round"/>'
        '</g>'
    )


NAV_ICONS = {
    "Kasir": "M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 3h5v2h-5V6zm0 4h5v2h-5v-2zM7 6h3v6H7V6zm0 8h10v4H7v-4z",
    "Riwayat": "M19.5 3.5L18 2l-1.5 1.5L15 2l-1.5 1.5L12 2l-1.5 1.5L9 2 7.5 3.5 6 2v14H3v3c0 1.66 1.34 3 3 3h12c1.66 0 3-1.34 3-3V2l-1.5 1.5zM15 20H6c-.55 0-1-.45-1-1v-1h10v2zm4-1c0 .55-.45 1-1 1s-1-.45-1-1v-3H8V5h11v14z",
    "Produk": "M20 2H4c-1 0-2 .9-2 2v3.01c0 .72.43 1.34 1 1.69V20c0 1.1 1.1 2 2 2h14c.9 0 2-.9 2-2V8.7c.57-.35 1-.97 1-1.69V4c0-1.1-1-2-2-2zm-5 12H9v-2h6v2zm5-7H4V4h16v3z",
    "Shift": "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z",
}

BRAND_CUP_PATH = "M20 3H4v10c0 2.21 1.79 4 4 4h6c2.21 0 4-1.79 4-4v-3h2c1.11 0 2-.9 2-2V5c0-1.11-.89-2-2-2zm0 5h-2V5h2v3zM4 19h16v2H4z"
SEARCH_PATH = "M15.5 14h-.79l-.28-.27A6.471 6.471 0 0 0 16 9.5 6.5 6.5 0 1 0 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"


def icon_path(d, x, y, fill, scale=0.85):
    return f'<g transform="translate({x},{y}) scale({scale})"><path d="{d}" fill="{fill}"/></g>'


def chrome(show_rail=True, active_nav="Kasir"):
    out = []
    # Base canvas
    out.append(rect(0, 0, 1280, 800, C["surface"], lid="SurfaceBackground"))
    # Android Status Bar (28dp)
    out.append('<g id="AndroidStatusBar">')
    out.append(rect(0, 0, 1280, 28, C["low"]))
    out.append(txt(20, 18, "08:15  •  Min, 6 Des", size=12, weight=500, fill=C["onSurfaceVar"]))
    out.append(txt(1260, 18, "Sinkron  •  Wi-Fi  •  94%", size=12, weight=500, fill=C["onSurfaceVar"], anchor="end"))
    out.append('</g>')
    # Android Gesture Bar (18dp)
    out.append('<g id="AndroidGestureBar">')
    out.append(rect(0, 782, 1280, 18, C["low"]))
    out.append(rect(586, 789, 108, 4, C["outline"], rx=2))
    out.append('</g>')

    if show_rail:
        out.append('<g id="NavigationRail">')
        out.append(rect(0, 28, 84, 754, C["low"]))
        out.append(line(84, 28, 84, 782, C["outlineVar"]))
        # Brand mark
        out.append(rect(18, 44, 48, 48, C["primary"], rx=14, lid="BrandLogo"))
        out.append(icon_path(BRAND_CUP_PATH, 31, 57, C["onPrimary"], scale=0.92))

        items = [("Kasir", 116), ("Riwayat", 184), ("Produk", 252), ("Shift", 320)]
        for name, y in items:
            active = name == active_nav
            out.append(f'<g id="NavItem_{name}">')
            if active:
                out.append(rect(14, y, 56, 32, C["secondaryContainer"], rx=16))
            dot_fill = C["onSecondaryContainer"] if active else C["onSurfaceVar"]
            out.append(icon_path(NAV_ICONS[name], 32, y + 6, dot_fill, scale=0.84))
            out.append(txt(42, y + 48, name, size=12, weight=600 if active else 500,
                           fill=C["onSurface"] if active else C["onSurfaceVar"], anchor="middle"))
            out.append('</g>')

        # Cashier Avatar
        out.append(rect(18, 716, 48, 48, C["primaryContainer"], rx=24, stroke=C["outlineVar"]))
        out.append(txt(42, 745, "RS", size=14, weight=700, fill=C["onPrimaryContainer"], anchor="middle"))
        out.append('</g>')
    return "\n".join(out)


def page_login():
    out = [chrome(show_rail=False)]
    # Left Card: Outlet + Cashier + Opening Cash
    out.append('<g id="LoginLeftCard">')
    out.append(rect(160, 108, 476, 584, C["lowest"], rx=24, stroke=C["outlineVar"]))
    out.append(rect(188, 136, 52, 52, C["primary"], rx=16))
    out.append(icon_path(BRAND_CUP_PATH, 202, 150, C["onPrimary"], scale=1.0))
    out.append(txt(254, 158, "Kopi Nusantara", size=22, weight=600))
    out.append(txt(254, 180, "Cabang Kemang • Shift Pagi (07:00 – 15:00)", size=13, fill=C["onSurfaceVar"]))

    out.append(txt(188, 224, "Pilih Kasir Bertugas", size=13, weight=500, fill=C["onSurfaceVar"]))
    cashiers = [
        ("RS", "Rina Sari", "Kasir Senior", True),
        ("BS", "Budi Santoso", "Barista & Kasir", False),
        ("SD", "Sari Dewi", "Supervisor Shift", False),
    ]
    for i, (ini, name, role, sel) in enumerate(cashiers):
        y = 238 + i * 76
        bg = C["primaryContainer"] if sel else C["low"]
        st = C["primary"] if sel else C["outlineVar"]
        out.append(rect(188, y, 420, 64, bg, rx=16, stroke=st))
        out.append(rect(202, y + 11, 42, 42, C["primary"] if sel else C["secondaryContainer"], rx=21))
        out.append(txt(223, y + 37, ini, size=14, weight=600,
                       fill=C["onPrimary"] if sel else C["onSecondaryContainer"], anchor="middle"))
        out.append(txt(258, y + 30, name, size=15, weight=600, fill=C["onPrimaryContainer"] if sel else C["onSurface"]))
        out.append(txt(258, y + 48, role, size=12, fill=C["onSurfaceVar"]))
        if sel:
            out.append(badge(520, y + 19, "Dipilih", C["primary"], C["onPrimary"], w=74, h=26))

    out.append(txt(188, 502, "Modal Awal Laci Kas (Rp)", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(rect(188, 514, 420, 52, C["lowest"], rx=12, stroke=C["outline"]))
    out.append(txt(204, 546, "500.000", size=16, weight=600))
    out.append('</g>')

    # Right Card: PIN Pad
    out.append('<g id="LoginPinCard">')
    out.append(rect(660, 108, 460, 584, C["lowest"], rx=24, stroke=C["outlineVar"]))
    out.append(txt(688, 154, "Masukkan PIN Kasir", size=20, weight=600))
    out.append(txt(688, 176, "Kasir: Rina Sari • 6 Digit PIN", size=13, fill=C["onSurfaceVar"]))

    for i in range(6):
        cx = 795 + i * 38
        filled = i < 4
        out.append(rect(cx, 206, 16, 16, C["primary"] if filled else "none", rx=8,
                        stroke=C["primary"] if filled else C["outline"], sw=2))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "Demo", "0", "Hapus"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 688 + col * 138
        ky = 260 + r * 72
        is_act = k in ("Demo", "Hapus")
        out.append(rect(kx, ky, 128, 60, C["container"] if is_act else C["low"], rx=16, stroke=C["outlineVar"]))
        out.append(txt(kx + 64, ky + 37, k, size=14 if is_act else 20, weight=600 if is_act else 500,
                       fill=C["onSurfaceVar"] if is_act else C["onSurface"], anchor="middle"))

    out.append(btn(688, 598, 404, 56, "Buka Shift & Masuk Kasir", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def page_pos():
    out = [chrome(True, "Kasir")]
    # Main Pane
    out.append('<g id="PosMainPane">')
    out.append(rect(104, 44, 628, 52, C["container"], rx=26, lid="SearchBar"))
    out.append(icon_path(SEARCH_PATH, 122, 60, C["onSurfaceVar"], scale=0.82))
    out.append(txt(150, 75, "Cari menu atau kode SKU...", size=15, fill=C["onSurfaceVar"]))
    out.append(badge(744, 57, "Shift Pagi • Rina", C["primaryContainer"], C["onPrimaryContainer"], w=136, h=28))

    cats = [("Semua", True, 86), ("Kopi", False, 76), ("Non-Kopi", False, 102), ("Makanan", False, 102), ("Pastry", False, 86)]
    cx = 104
    for name, act, w in cats:
        out.append(rect(cx, 110, w, 48, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + w / 2, 139, name, size=14, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))
        cx += w + 8

    prods = [
        ("Kopi Susu Gula Aren", "Rp 28.000", "Kopi", 2, None, "iced"),
        ("Americano Arabika", "Rp 24.000", "Kopi", 0, None, "coffee"),
        ("Caffe Latte", "Rp 32.000", "Kopi", 0, None, "coffee"),
        ("Matcha Oat Latte", "Rp 36.000", "Non-Kopi", 1, ("Sisa 3", C["tertiaryContainer"], C["onTertiaryContainer"]), "tea"),
        ("Cokelat Signature", "Rp 32.000", "Non-Kopi", 0, None, "iced"),
        ("Lychee Iced Tea", "Rp 26.000", "Non-Kopi", 0, None, "tea"),
        ("Nasi Goreng Kampung", "Rp 42.000", "Makanan", 0, None, "food"),
        ("Chicken Katsu Curry", "Rp 48.000", "Makanan", 0, ("Sisa 2", C["tertiaryContainer"], C["onTertiaryContainer"]), "food"),
        ("Butter Croissant", "Rp 25.000", "Pastry", 1, None, "pastry"),
    ]
    for i, (name, price, cat, qty, tag, art_kind) in enumerate(prods):
        r, col = divmod(i, 3)
        px = 104 + col * 262
        py = 172 + r * 198
        out.append(f'<g id="ProductCard_{i+1}">')
        out.append(rect(px, py, 250, 186, C["lowest"], rx=16,
                        stroke=C["primary"] if qty else C["outlineVar"], sw=2 if qty else 1))
        out.append(rect(px + 10, py + 10, 230, 92, C["container"], rx=10))
        out.append(product_art(art_kind, px + 125, py + 56))
        if qty:
            out.append(rect(px + 206, py + 18, 28, 28, C["primary"], rx=14))
            out.append(txt(px + 220, py + 37, str(qty), size=13, weight=700, fill=C["onPrimary"], anchor="middle"))
        if tag:
            out.append(badge(px + 18, py + 70, tag[0], tag[1], tag[2], w=68, h=24))
        out.append(txt(px + 12, py + 126, name, size=15, weight=500))
        out.append(txt(px + 12, py + 168, price, size=15, weight=700, fill=C["primary"]))
        out.append(txt(px + 238, py + 168, cat, size=12, fill=C["onSurfaceVar"], anchor="end"))
        out.append('</g>')
    out.append('</g>')

    # Supporting Pane: Live Order Ticket (380dp)
    out.append('<g id="OrderTicketPane">')
    out.append(rect(900, 28, 380, 754, C["lowest"]))
    out.append(line(900, 28, 900, 782, C["outlineVar"]))
    out.append(txt(918, 62, "#KSR-0148", size=18, weight=600))
    out.append(txt(918, 80, "Pesanan Aktif", size=12, fill=C["onSurfaceVar"]))
    out.append(rect(1124, 42, 92, 44, C["low"], rx=12, stroke=C["outlineVar"]))
    out.append(txt(1170, 69, "Meja 04", size=13, weight=500, anchor="middle"))

    # Segmented Dine-In / Takeaway
    out.append(rect(918, 98, 344, 48, C["lowest"], rx=24, stroke=C["outline"]))
    out.append(rect(919, 99, 171, 46, C["secondaryContainer"], rx=23))
    out.append(txt(1004, 127, "Dine-In", size=14, weight=600, fill=C["onSecondaryContainer"], anchor="middle"))
    out.append(txt(1176, 127, "Takeaway", size=14, weight=500, fill=C["onSurface"], anchor="middle"))
    out.append(line(900, 160, 1280, 160, C["outlineVar"]))

    cart_items = [
        ("Kopi Susu Gula Aren", "Es • Regular • Normal", "Rp 56.000", "2"),
        ("Butter Croissant", "Dipanaskan", "Rp 25.000", "1"),
        ("Matcha Oat Latte", "Es • Large • Sedikit Gula", "Rp 42.000", "1"),
    ]
    for i, (name, mod, price, qty) in enumerate(cart_items):
        cy = 176 + i * 110
        out.append(rect(916, cy, 348, 98, C["low"], rx=12))
        out.append(txt(928, cy + 24, name, size=14, weight=600))
        out.append(txt(928, cy + 42, mod, size=12, fill=C["onSurfaceVar"]))
        out.append(txt(1252, cy + 24, price, size=14, weight=700, anchor="end"))
        out.append(rect(1134, cy + 50, 40, 38, C["lowest"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(1154, cy + 75, "−", size=18, weight=600, anchor="middle"))
        out.append(txt(1192, cy + 74, qty, size=14, weight=600, anchor="middle"))
        out.append(rect(1210, cy + 50, 40, 38, C["lowest"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(1230, cy + 75, "+", size=18, weight=600, anchor="middle"))

    # Footer
    out.append(line(900, 560, 1280, 560, C["outlineVar"]))
    out.append(txt(918, 594, "Subtotal", size=14, fill=C["onSurfaceVar"]))
    out.append(txt(1262, 594, "Rp 123.000", size=14, fill=C["onSurfaceVar"], anchor="end"))
    out.append(txt(918, 622, "PB1 (10%)", size=14, fill=C["onSurfaceVar"]))
    out.append(txt(1262, 622, "Rp 12.300", size=14, fill=C["onSurfaceVar"], anchor="end"))
    out.append(line(918, 638, 1262, 638, C["outlineVar"], dash="4 4"))
    out.append(txt(918, 668, "Total", size=18, weight=700))
    out.append(txt(1262, 668, "Rp 135.300", size=18, weight=700, anchor="end"))
    out.append(btn(918, 704, 92, 56, "Draft", C["secondaryContainer"], C["onSecondaryContainer"]))
    out.append(btn(1018, 704, 244, 56, "Bayar Rp 135.300", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def page_checkout():
    out = [chrome(True, "Kasir")]
    out.append('<g id="CheckoutLeftPane">')
    out.append(txt(112, 74, "←  Pembayaran", size=22, weight=600))
    out.append(txt(144, 96, "#KSR-0148 • Dine-In • Meja 04", size=13, fill=C["onSurfaceVar"]))

    out.append(rect(112, 114, 676, 84, C["primaryContainer"], rx=16))
    out.append(txt(134, 142, "Total Tagihan", size=13, weight=500, fill=C["onPrimaryContainer"]))
    out.append(txt(134, 178, "Rp 135.300", size=30, weight=700, fill=C["onPrimaryContainer"]))
    out.append(badge(690, 143, "4 item", C["lowest"], C["onSurfaceVar"], w=76, h=28))

    out.append(txt(112, 224, "Metode Pembayaran", size=13, weight=500, fill=C["onSurfaceVar"]))
    methods = [("Tunai", True), ("QRIS", False), ("Kartu EDC", False), ("Split Bill", False)]
    for i, (m, act) in enumerate(methods):
        mx = 112 + i * 172
        out.append(rect(mx, 236, 160, 64, C["secondaryContainer"] if act else C["lowest"], rx=16,
                        stroke=C["primary"] if act else C["outlineVar"], sw=2 if act else 1))
        out.append(txt(mx + 80, 274, m, size=14, weight=600,
                       fill=C["onSecondaryContainer"] if act else C["onSurface"], anchor="middle"))

    out.append(rect(112, 316, 676, 442, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(rect(132, 336, 310, 74, C["low"], rx=12))
    out.append(txt(148, 360, "Uang Diterima", size=12, fill=C["onSurfaceVar"]))
    out.append(txt(148, 392, "Rp 150.000", size=22, weight=700))

    out.append(rect(458, 336, 310, 74, C["low"], rx=12))
    out.append(txt(474, 360, "Kembalian", size=12, fill=C["onSurfaceVar"]))
    out.append(txt(474, 392, "Rp 14.700", size=22, weight=700, fill=C["primary"]))

    chips = ["Uang Pas", "Rp 150.000", "Rp 200.000"]
    for i, ch in enumerate(chips):
        cx = 132 + i * 144
        act = i == 1
        out.append(rect(cx, 426, 134, 46, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + 67, 454, ch, size=13, weight=600,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))

    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "000"]
    for idx, k in enumerate(keys):
        r, col = divmod(idx, 3)
        kx = 132 + col * 214
        ky = 488 + r * 64
        out.append(rect(kx, ky, 204, 54, C["container"] if k == "C" else C["low"], rx=14, stroke=C["outlineVar"]))
        out.append(txt(kx + 102, ky + 34, k, size=18, weight=500, anchor="middle"))
    out.append('</g>')

    # Right Receipt Preview
    out.append('<g id="ReceiptPreviewPane">')
    out.append(rect(816, 28, 464, 754, C["low"]))
    out.append(line(816, 28, 816, 782, C["outlineVar"]))
    out.append(txt(840, 68, "Preview Struk", size=18, weight=600))
    out.append(rect(840, 86, 416, 588, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(1048, 126, "KOPI NUSANTARA KEMANG", size=14, weight=700, font=MONO, anchor="middle"))
    out.append(txt(1048, 148, "Jl. Kemang Raya No. 42, Jakarta", size=12, fill=C["onSurfaceVar"], font=MONO, anchor="middle"))
    out.append(txt(1048, 168, "06 Des 2026 • 08:15 • Kasir: Rina", size=12, fill=C["onSurfaceVar"], font=MONO, anchor="middle"))
    out.append(line(864, 188, 1232, 188, C["outlineVar"], dash="4 4"))

    rows = [
        ("Order", "#KSR-0148"),
        ("Tipe", "Dine-In (Meja 04)"),
        ("---", ""),
        ("2x Kopi Susu Gula Aren", "Rp 56.000"),
        ("1x Butter Croissant", "Rp 25.000"),
        ("1x Matcha Oat Latte", "Rp 42.000"),
        ("---", ""),
        ("Subtotal", "Rp 123.000"),
        ("PB1 (10%)", "Rp 12.300"),
        ("TOTAL", "Rp 135.300"),
        ("---", ""),
        ("Metode", "Tunai"),
        ("Dibayar", "Rp 150.000"),
        ("Kembalian", "Rp 14.700"),
    ]
    ry = 216
    for k, v in rows:
        if k == "---":
            out.append(line(864, ry - 6, 1232, ry - 6, C["outlineVar"], dash="4 4"))
            ry += 16
        else:
            w = 700 if k == "TOTAL" else 400
            out.append(txt(864, ry, k, size=13, weight=w, font=MONO))
            out.append(txt(1232, ry, v, size=13, weight=w, font=MONO, anchor="end"))
            ry += 28

    out.append(btn(840, 700, 416, 56, "Selesaikan & Cetak Struk", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


def page_history():
    out = [chrome(True, "Riwayat")]
    # List Pane
    out.append('<g id="HistoryListPane">')
    out.append(line(580, 28, 580, 782, C["outlineVar"]))
    out.append(txt(104, 70, "Riwayat Transaksi", size=22, weight=600))
    out.append(rect(104, 88, 456, 52, C["container"], rx=26))
    out.append(icon_path(SEARCH_PATH, 122, 104, C["onSurfaceVar"], scale=0.82))
    out.append(txt(150, 119, "Cari nomor pesanan...", size=15, fill=C["onSurfaceVar"]))

    for i, (st, act) in enumerate([("Semua", True), ("Lunas", False), ("Pending", False), ("Batal", False)]):
        cx = 104 + i * 96
        out.append(rect(cx, 152, 88, 44, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(cx + 44, 179, st, size=13, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))

    txs = [
        ("#KSR-0147", "08:08 • QRIS • Dine-In • Meja 02", "Rp 97.900", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], True),
        ("#KSR-0146", "07:54 • Tunai • Takeaway", "Rp 184.800", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0145", "07:39 • QRIS • Dine-In • Meja 06", "Rp 81.400", "Pending", C["tertiaryContainer"], C["onTertiaryContainer"], False),
        ("#KSR-0144", "07:22 • Tunai • Takeaway", "Rp 158.400", "Lunas", C["primaryContainer"], C["onPrimaryContainer"], False),
        ("#KSR-0143", "07:10 • Kartu • Takeaway", "Rp 39.600", "Batal", C["errorContainer"], C["onErrorContainer"], False),
    ]
    for i, (tid, meta, tot, st, bg, fg, sel) in enumerate(txs):
        ty = 212 + i * 94
        out.append(rect(104, ty, 456, 82, C["secondaryContainer"] if sel else C["lowest"], rx=16,
                        stroke=C["primary"] if sel else C["outlineVar"]))
        out.append(txt(120, ty + 30, tid, size=15, weight=700))
        out.append(badge(474, ty + 14, st, bg, fg, w=72, h=24))
        out.append(txt(120, ty + 62, meta, size=13, fill=C["onSurfaceVar"]))
        out.append(txt(544, ty + 62, tot, size=14, weight=700, anchor="end"))
    out.append('</g>')

    # Detail Pane
    out.append('<g id="HistoryDetailPane">')
    out.append(txt(612, 74, "Pesanan #KSR-0147", size=22, weight=600))
    out.append(txt(612, 96, "08:08 • Kasir: Rina Sari • Dine-In • Meja 02", size=13, fill=C["onSurfaceVar"]))
    out.append(badge(1176, 56, "Lunas", C["primaryContainer"], C["onPrimaryContainer"], w=72, h=26))

    out.append(rect(612, 120, 636, 260, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(634, 152, "Rincian Item", size=13, weight=500, fill=C["onSurfaceVar"]))
    items = [
        ("2x Caffe Latte (Es, Regular)", "Rp 64.000", False),
        ("1x Butter Croissant", "Rp 25.000", False),
        ("---", "", False),
        ("Subtotal", "Rp 89.000", False),
        ("PB1 (10%)", "Rp 8.900", False),
        ("Total (QRIS)", "Rp 97.900", True),
    ]
    iy = 186
    for k, v, bold in items:
        if k == "---":
            out.append(line(634, iy - 6, 1226, iy - 6, C["outlineVar"], dash="4 4"))
            iy += 18
        else:
            out.append(txt(634, iy, k, size=16 if bold else 14, weight=700 if bold else 400))
            out.append(txt(1226, iy, v, size=16 if bold else 14, weight=700 if bold else 500, anchor="end"))
            iy += 32

    out.append(btn(612, 404, 190, 48, "Cetak Ulang Struk", C["secondaryContainer"], C["onSecondaryContainer"]))
    out.append(btn(814, 404, 196, 48, "Batalkan & Refund", C["lowest"], C["error"], stroke=C["error"]))
    out.append('</g>')
    return "\n".join(out)


def page_products():
    out = [chrome(True, "Produk")]
    out.append('<g id="ProductsScreen">')
    out.append(txt(108, 72, "Manajemen Produk & Stok", size=22, weight=600))
    out.append(txt(108, 94, "Perubahan ketersediaan langsung sinkron ke layar Kasir", size=13, fill=C["onSurfaceVar"]))
    out.append(btn(1084, 50, 168, 48, "+ Tambah Menu", C["primary"], C["onPrimary"]))

    out.append(rect(108, 114, 720, 52, C["container"], rx=26))
    out.append(icon_path(SEARCH_PATH, 126, 130, C["onSurfaceVar"], scale=0.82))
    out.append(txt(154, 145, "Cari produk atau kategori...", size=15, fill=C["onSurfaceVar"]))

    for i, (f, act, w) in enumerate([("Semua", True, 92), ("Stok Menipis", False, 126), ("Habis", False, 86)]):
        fx = 844 + i * 108 if i < 2 else 1078
        if i == 1:
            fx = 944
        out.append(rect(fx, 116, w, 48, C["secondaryContainer"] if act else C["lowest"], rx=12,
                        stroke=None if act else C["outlineVar"]))
        out.append(txt(fx + w / 2, 145, f, size=13, weight=600 if act else 500,
                       fill=C["onSecondaryContainer"] if act else C["onSurfaceVar"], anchor="middle"))

    prods = [
        ("Kopi Susu Gula Aren", "Kopi • Rp 28.000", "Stok 24", C["high"], C["onSurfaceVar"], True, 24),
        ("Americano Arabika", "Kopi • Rp 24.000", "Stok 30", C["high"], C["onSurfaceVar"], True, 30),
        ("Caffe Latte", "Kopi • Rp 32.000", "Stok 18", C["high"], C["onSurfaceVar"], True, 18),
        ("Matcha Oat Latte", "Non-Kopi • Rp 36.000", "Menipis (3)", C["tertiaryContainer"], C["onTertiaryContainer"], True, 3),
        ("Chicken Katsu Curry", "Makanan • Rp 48.000", "Menipis (2)", C["tertiaryContainer"], C["onTertiaryContainer"], True, 2),
        ("Pain au Chocolat", "Pastry • Rp 29.000", "Habis", C["errorContainer"], C["onErrorContainer"], False, 0),
    ]
    for i, (name, meta, st, bg, fg, avail, qty) in enumerate(prods):
        r, col = divmod(i, 2)
        cx = 108 + col * 578
        cy = 184 + r * 146
        out.append(f'<g id="InventoryCard_{i+1}">')
        out.append(rect(cx, cy, 562, 132, C["lowest"], rx=16, stroke=C["outlineVar"]))
        out.append(txt(cx + 18, cy + 32, name, size=15, weight=600))
        out.append(txt(cx + 18, cy + 54, meta, size=13, fill=C["onSurfaceVar"]))
        out.append(badge(cx + 444, cy + 16, st, bg, fg, w=100, h=26))
        out.append(line(cx + 18, cy + 72, cx + 544, cy + 72, C["outlineVar"]))
        out.append(rect(cx + 18, cy + 84, 42, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(cx + 39, cy + 108, "−", size=18, weight=600, anchor="middle"))
        out.append(txt(cx + 76, cy + 107, str(qty), size=14, weight=600, anchor="middle"))
        out.append(rect(cx + 94, cy + 84, 42, 36, C["low"], rx=10, stroke=C["outlineVar"]))
        out.append(txt(cx + 115, cy + 108, "+", size=18, weight=600, anchor="middle"))
        out.append(txt(cx + 474, cy + 107, "Tersedia" if avail else "Nonaktif", size=13, fill=C["onSurfaceVar"], anchor="end"))
        # M3 Switch
        out.append(rect(cx + 492, cy + 86, 52, 32, C["primary"] if avail else C["high"], rx=16,
                        stroke=C["primary"] if avail else C["outline"], sw=2))
        out.append(rect(cx + (516 if avail else 499), cy + (91 if avail else 94), 22 if avail else 16, 22 if avail else 16,
                        C["onPrimary"] if avail else C["outline"], rx=11))
        out.append('</g>')
    out.append('</g>')
    return "\n".join(out)


def page_shift():
    out = [chrome(True, "Shift")]
    out.append('<g id="ShiftScreen">')
    out.append(txt(112, 74, "Ringkasan & Tutup Shift", size=22, weight=600))
    out.append(txt(112, 96, "Shift Pagi • Rina Sari • 07:00 – 15:00", size=13, fill=C["onSurfaceVar"]))
    out.append(badge(1148, 56, "Shift Aktif", C["primaryContainer"], C["onPrimaryContainer"], w=96, h=28))

    # Left Column: Financial Summary + Operational Stats
    out.append(rect(112, 120, 588, 286, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(134, 152, "Ringkasan Keuangan Shift", size=13, weight=500, fill=C["onSurfaceVar"]))
    fin_rows = [
        ("Modal Awal Laci", "Rp 500.000", False),
        ("Penjualan Tunai (2 trx)", "Rp 343.200", False),
        ("Penjualan QRIS (1 trx)", "Rp 97.900", False),
        ("Kartu EDC & Split (0 trx)", "Rp 0", False),
        ("Total Penjualan Kotor", "Rp 441.100", False),
        ("Ekspektasi Tunai di Laci", "Rp 843.200", True),
    ]
    fy = 186
    for k, v, strong in fin_rows:
        if strong:
            out.append(line(134, fy - 20, 678, fy - 20, C["outlineVar"]))
        out.append(txt(134, fy, k, size=16 if strong else 14, weight=700 if strong else 400))
        out.append(txt(678, fy, v, size=16 if strong else 14, weight=700 if strong else 500,
                       fill=C["primary"] if strong else C["onSurface"], anchor="end"))
        fy += 36

    out.append(rect(112, 424, 588, 166, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(134, 456, "Statistik Operasional", size=13, weight=500, fill=C["onSurfaceVar"]))
    for i, (k, v) in enumerate([("Transaksi Lunas", "3 pesanan"), ("Transaksi Dibatalkan / Refund", "1 pesanan"), ("Rata-rata Nilai Pesanan", "Rp 147.033")]):
        sy = 490 + i * 34
        out.append(txt(134, sy, k, size=14))
        out.append(txt(678, sy, v, size=14, weight=600, anchor="end"))

    # Right Column: Cash Drawer Reconciliation
    out.append(rect(724, 120, 520, 326, C["lowest"], rx=16, stroke=C["outlineVar"]))
    out.append(txt(746, 152, "Rekonsiliasi Laci Kas", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(txt(746, 186, "Hitung Uang Tunai Aktual di Laci (Rp)", size=13, weight=500, fill=C["onSurfaceVar"]))
    out.append(rect(746, 198, 476, 52, C["lowest"], rx=12, stroke=C["outline"]))
    out.append(txt(764, 230, "845.000", size=16, weight=600))
    out.append(badge(746, 268, "Kas Lebih Rp 1.800 dari ekspektasi", C["tertiaryContainer"], C["onTertiaryContainer"], w=264, h=28))
    out.append(txt(746, 324, "Pastikan uang fisik di laci sudah dihitung sebelum menutup shift.", size=13, fill=C["onSurfaceVar"]))
    out.append(btn(746, 364, 476, 56, "Tutup Shift & Cetak Laporan", C["primary"], C["onPrimary"]))
    out.append('</g>')
    return "\n".join(out)


PAGES = [
    ("01-login-shift.svg", "01 — Login & Buka Shift", page_login),
    ("02-kasir-pos.svg", "02 — Kasir / POS Utama", page_pos),
    ("03-pembayaran-struk.svg", "03 — Pembayaran & Preview Struk", page_checkout),
    ("04-riwayat-transaksi.svg", "04 — Riwayat Transaksi (List-Detail)", page_history),
    ("05-produk-stok.svg", "05 — Manajemen Produk & Stok", page_products),
    ("06-ringkasan-shift.svg", "06 — Ringkasan & Tutup Shift", page_shift),
]

board_parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="4080" height="1840" viewBox="0 0 4080 1840">',
    rect(0, 0, 4080, 1840, "#141817", lid="CanvasBackground"),
]

for idx, (fname, title, fn) in enumerate(PAGES):
    inner = fn()
    svg_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="800" viewBox="0 0 1280 800">\n'
        f'{inner}\n</svg>\n'
    )
    ET.fromstring(svg_doc)  # validate XML
    path = os.path.join(OUT_DIR, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_doc)

    row, col = divmod(idx, 3)
    ox = 60 + col * 1340
    oy = 90 + row * 900
    board_parts.append(txt(ox, oy - 22, title, size=24, weight=600, fill="#E3E9E6"))
    board_parts.append(f'<g id="Artboard_{idx+1}" transform="translate({ox},{oy})">{inner}</g>')

board_parts.append("</svg>\n")
board_svg = '<?xml version="1.0" encoding="UTF-8"?>\n' + "\n".join(board_parts)
ET.fromstring(board_svg)
with open(os.path.join(OUT_DIR, "00-all-6-pages-board.svg"), "w", encoding="utf-8") as f:
    f.write(board_svg)

print(f"Generated {len(PAGES) + 1} editable SVG files in {OUT_DIR}")
