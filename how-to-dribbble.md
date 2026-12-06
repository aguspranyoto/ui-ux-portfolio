# How to Create a Dribbble-Style UI Showcase Image

Panduan cepat mengubah layar desain (SVG / PNG) menjadi satu gambar showcase bergaya Dribbble (layout miring `-20°`, soft drop shadow, studio gradient background) tanpa AI artifacts dan dengan teks UI yang tetap tajam.

---

## 1. Siapkan Layar Desain
Pastikan tiap halaman UI sudah diekspor sebagai **SVG** atau **PNG** beresolusi tinggi (misalnya dari `figcraft-svg/` atau export Figma/Pencil).

---

## 2. Buat File `showcase.html`
Simpan template berikut (misalnya `showcase.html` di folder project desainmu), lalu ganti path `src` pada tiap `<img>` dengan file SVG/PNG milikmu:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      width: 1600px;
      height: 1200px;
      overflow: hidden;
    }
    .canvas {
      position: relative;
      width: 1600px;
      height: 1200px;
      overflow: hidden;
      /* Sesuaikan warna gradient dengan palet desainmu */
      background:
        radial-gradient(circle at 18% 22%, rgba(167, 243, 208, 0.55) 0%, transparent 52%),
        radial-gradient(circle at 82% 78%, rgba(153, 246, 228, 0.50) 0%, transparent 50%),
        radial-gradient(circle at 78% 18%, rgba(254, 243, 199, 0.45) 0%, transparent 48%),
        linear-gradient(135deg, #e2f1ec 0%, #f5f7f2 48%, #d7ebe3 100%);
    }
    .card {
      position: absolute;
      /* Rasio 16:10 untuk tablet 1280x800 (untuk mobile 9:19.5 pakai misal 320x693) */
      width: 680px;
      height: 425px;
      border-radius: 22px;
      overflow: hidden;
      background: #ffffff;
      border: 1px solid rgba(15, 23, 42, 0.07);
      box-shadow:
        0 34px 70px -18px rgba(10, 46, 36, 0.24),
        0 14px 28px -10px rgba(10, 46, 36, 0.14);
      transform: rotate(-20deg);
      transform-origin: center center;
    }
    .card.hero {
      box-shadow:
        0 44px 90px -18px rgba(10, 46, 36, 0.30),
        0 18px 36px -10px rgba(10, 46, 36, 0.16);
      z-index: 5;
    }
    .card img {
      width: 100%;
      height: 100%;
      display: block;
      object-fit: cover;
    }
  </style>
</head>
<body>
  <div class="canvas">
    <!-- Top-Left (col -1, row -1) -->
    <div class="card" style="left: -385px; top: 191px;">
      <img src="./figcraft-svg/06-ringkasan-shift.svg" alt="Screen 6" />
    </div>

    <!-- Top (col 0, row -1) -->
    <div class="card" style="left: 299px; top: -57px;">
      <img src="./figcraft-svg/01-login-shift.svg" alt="Screen 1" />
    </div>

    <!-- Left (col -1, row 0) -->
    <div class="card" style="left: -224px; top: 636px;">
      <img src="./figcraft-svg/04-riwayat-transaksi.svg" alt="Screen 4" />
    </div>

    <!-- Center Hero (col 0, row 0) -->
    <div class="card hero" style="left: 460px; top: 388px;">
      <img src="./figcraft-svg/02-kasir-pos.svg" alt="Screen 2 (Hero)" />
    </div>

    <!-- Right (col +1, row 0) -->
    <div class="card" style="left: 1144px; top: 140px;">
      <img src="./figcraft-svg/03-pembayaran-struk.svg" alt="Screen 3" />
    </div>

    <!-- Bottom (col 0, row +1) -->
    <div class="card" style="left: 621px; top: 833px;">
      <img src="./figcraft-svg/05-produk-stok.svg" alt="Screen 5" />
    </div>

    <!-- Bottom-Right (col +1, row +1) -->
    <div class="card" style="left: 1305px; top: 585px;">
      <img src="./figcraft-svg/06-ringkasan-shift.svg" alt="Screen 6" />
    </div>
  </div>
</body>
</html>
```

---

## 3. Render ke PNG Pakai Brave Headless
Jalankan perintah ini di terminal (dari folder yang berisi `showcase.html`):

```bash
"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
  --headless \
  --disable-gpu \
  --hide-scrollbars \
  --window-size=1600,1200 \
  --force-device-scale-factor=1 \
  --screenshot="./dribbble-showcase.png" \
  "file://$(pwd)/showcase.html"
```

> **Tips:** Gunakan `--force-device-scale-factor=2` kalau mau output `3200×2400` (Retina/HiDPI).

---

## 4. Rumus Posisi Grid Miring (`-20°`)
Kalau nanti kamu pakai ukuran kartu berbeda (misalnya layar **Mobile** `340×736` atau **Desktop** `720×405`), kamu bisa hitung posisi `left` dan `top` agar jarak antar kartu tetap rapi sejajar:

Misal ukuran kartu `W × H`, dan jarak antar kartu (gutter) `G = 48`:
- **Geser 1 kolom ke kanan (`+X`)**:
  `dx = (W + G) * 0.94`, `dy = -(W + G) * 0.34`
- **Geser 1 baris ke bawah (`+Y`)**:
  `dx = (H + G) * 0.34`, `dy = (H + G) * 0.94`

Mulai dari kartu **Hero** di tengah canvas:
`left = (1600 - W) / 2`, `top = (1200 - H) / 2`, lalu tambah/kurangi `dx, dy` untuk kartu di sekitarnya.
