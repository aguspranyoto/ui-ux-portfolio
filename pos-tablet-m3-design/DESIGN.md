# KasirKu POS — Android Tablet Material Design 3 Specification

**Reading this as:** Operational F&B / Café Point-of-Sale for Indonesian cashiers working 6–8 hour shifts under bright café lighting, with a calm, high-contrast Material Design 3 Adaptive interface on Android Tablets (primary: 1280×800dp Expanded landscape; adaptive to Medium 600–840dp and Compact < 600dp).

**Inferences locked (default):** F&B / Café workflow (Dine-In / Takeaway, Table number, Item modifiers), Bahasa Indonesia, IDR (`Rp`) currency, Light Mode default with first-class Dark Mode, 5 full operational pages.

---

## 1. Information Architecture & Adaptive Structure

Built for **Jetpack Compose + Material 3 Adaptive + Jetpack Navigation 3**:

| Window Size Class | Width | Navigation | Multi-Pane Behavior |
| --- | --- | --- | --- |
| **Expanded** (Primary Tablet) | ≥ 840dp (1280×800dp) | Persistent `NavigationRail` (80dp) via `NavigationSuiteScaffold` | 2-pane (`SupportingPaneSceneStrategy` on Kasir, `ListDetailSceneStrategy` on Riwayat, 2-pane split on Checkout & Produk/Shift) |
| **Medium** (Small Tablet / Unfolded) | 600–839dp | `NavigationRail` (80dp) | 2-pane with narrower supporting pane (320dp) or collapsible sheet for Cart |
| **Compact** (Phone / Split-Screen) | < 600dp | Bottom `NavigationBar` (4 destinations) | Single pane; Cart opens as Modal Bottom Sheet with persistent bottom checkout bar |

### Top-Level Destinations (Navigation Rail)
1. **Kasir** (`point_of_sale`) — Active order taking + live order ticket
2. **Riwayat** (`receipt_long`) — Transaction list + receipt detail
3. **Produk** (`inventory_2`) — Catalog, availability switches, low-stock alerts
4. **Shift** (`schedule`) — Shift cash reconciliation & close-shift report

*(Page 1 — **Login & Buka Shift** sits outside `NavigationSuiteScaffold` until cashier PIN is verified; `isNavBarVisible = false`.)*

### Signature Element
**Live Split-Counter Order Ticket (`380dp` trailing supporting pane):** A calm, high-contrast operational ticket pinned to the right edge of the Kasir screen with segmented Dine-In / Takeaway toggle, tabular IDR totals, and a single 56dp M3 Filled pill CTA (`Bayar Rp …`) anchored in the lower-right thumb zone.

---

## 2. Material Design 3 Color System

Tonal Deep Pine / Emerald palette chosen for 8-hour shift legibility under overhead café lighting. Zero raw hex in components — every UI surface binds to an M3 `ColorScheme` role.

| M3 Color Role | Light Mode | Dark Mode | Contrast Verification |
| --- | --- | --- | --- |
| `primary` | `#006B5B` | `#5DDBBF` | Light: `#FFFFFF` on `#006B5B` = **6.3:1** (AA/AAA) |
| `onPrimary` | `#FFFFFF` | `#00382E` | Dark: `#00382E` on `#5DDBBF` = **10.4:1** |
| `primaryContainer` | `#9CF4DE` | `#005144` | Light: `#00201A` on `#9CF4DE` = **13.9:1** |
| `onPrimaryContainer` | `#00201A` | `#9CF4DE` | Dark: `#9CF4DE` on `#005144` = **8.1:1** |
| `secondary` | `#4A635D` | `#B1CCC4` | Light: `#FFFFFF` on `#4A635D` = **6.5:1** |
| `secondaryContainer` | `#CCE8E0` | `#334B45` | Light: `#06201B` on `#CCE8E0` = **12.1:1** |
| `onSecondaryContainer` | `#06201B` | `#CCE8E0` | Dark: `#CCE8E0` on `#334B45` = **7.4:1** |
| `tertiary` (Pending / Dine-In) | `#7D5700` | `#F7BD48` | Light: `#FFFFFF` on `#7D5700` = **5.9:1** |
| `tertiaryContainer` | `#FFDEA6` | `#5F4100` | Light: `#271900` on `#FFDEA6` = **12.6:1** |
| `onTertiaryContainer` | `#271900` | `#FFDEA6` | Dark: `#FFDEA6` on `#5F4100` = **8.4:1** |
| `error` (Void / Habis) | `#BA1A1A` | `#FFB4AB` | Light: `#FFFFFF` on `#BA1A1A` = **6.4:1** |
| `errorContainer` | `#FFDAD6` | `#93000A` | Light: `#410002` on `#FFDAD6` = **13.8:1** |
| `onErrorContainer` | `#410002` | `#FFDAD6` | Dark: `#FFDAD6` on `#93000A` = **7.9:1** |
| `surface` | `#F7FAF8` | `#0F1513` | — |
| `surfaceContainerLowest` | `#FFFFFF` | `#0A0F0E` | Product cards, order ticket, receipt |
| `surfaceContainerLow` | `#F1F5F3` | `#171D1B` | Navigation rail, list backgrounds |
| `surfaceContainer` | `#EBF0EE` | `#1B211F` | Search bar, inactive chips |
| `surfaceContainerHigh` | `#E5EBE8` | `#252B29` | Selected list rows, numpad keys |
| `onSurface` | `#171D1B` | `#DFE4E1` | Light: **16.4:1** on `#F7FAF8`; Dark: **14.2:1** on `#0F1513` |
| `onSurfaceVariant` | `#3F4946` | `#BFC9C5` | Light: **8.9:1** on `#F7FAF8`; Dark: **10.5:1** on `#0F1513` |
| `outline` | `#6F7976` | `#89938F` | Light: **4.2:1** (≥ 3:1 control boundary) |
| `outlineVariant` | `#BFC9C5` | `#3F4946` | Hairline dividers & card borders |

---

## 3. Typography, Spacing, Shape & Elevation

- **Font Family:** `Roboto` (Android system default) with `font-variant-numeric: tabular-nums` enforced on every price, quantity, subtotal, tax, and PIN digit.
- **M3 Type Scale (`sp`):**
  - `headlineLarge`: 32sp / 40sp (Total Bayar on Checkout)
  - `headlineSmall`: 24sp / 32sp (Screen titles, Shift totals)
  - `titleMedium`: 16sp / 24sp, Medium 500 (Product card names, section headers)
  - `titleSmall`: 14sp / 20sp, Medium 500 (Cart line items, tabs)
  - `bodyMedium`: 14sp / 20sp, Regular 400 (Modifiers, timestamps, helper text)
  - `labelLarge`: 14sp / 20sp, Medium 500 (Buttons, filter chips)
  - `labelMedium`: 12sp / 16sp, Medium 500 (Nav rail labels, status badges)
- **Spacing Scale:** 4dp base (`4, 8, 12, 16, 20, 24, 32dp`). Minimum 8dp gap between adjacent interactive controls.
- **Touch Targets:** Minimum **48×48dp** on all buttons, chips, steppers, switches, and keypad digits (56–64dp for high-frequency PIN & Checkout numpad keys).
- **Shape (Concentric Radius):**
  - Outer containers / panes: `16dp` (`RoundedCornerShape(16.dp)`)
  - Product cards / dialogs: `16dp` (inner image/badge: `12dp` with `4dp`–`8dp` inset)
  - Filter chips & text fields: `12dp`
  - Primary CTAs & Segmented buttons: `Full` (`999dp` pill)
- **Elevation:** Tonal elevation first (`surfaceContainerLowest` → `surfaceContainerHigh`). Shadows reserved exclusively for modal dialogs and bottom sheets.

---

## 4. Full-Page Specifications (5 Screens)

### Page 1 — Login & Buka Shift (PIN Kasir)
- **Layout:** 2-column centered tablet split (max-width `920dp` inside `1280×800dp`):
  - **Leading pane:** Outlet identity (*Kopi Nusantara — Cabang Kemang*), date/time, cashier profile cards (`Rina Sari`, `Budi Santoso`, `Sari Dewi`), and initial cash drawer input (`Modal Awal Kas: Rp 500.000`).
  - **Trailing pane:** 6-digit PIN dot indicator + 3×4 tactile numeric keypad (`64×56dp` keys, `12dp` gap) + clear error message (`PIN salah. Sisa 2 percobaan.`) + primary `Buka Shift` button.
- **States:** Empty PIN, Typing, Invalid PIN (inline error near dots), Loading verification, Unlocked.

### Page 2 — Layar Kasir / POS Utama (`SupportingPaneSceneStrategy`)
- **Main Pane (left/center):**
  - Edge-to-edge top bar with `SearchBar` (`Cari menu atau scan barcode…`), quick clear button, and active shift chip (`Shift Pagi • Rina`).
  - Horizontal `FilterChip` bar: `Semua`, `Kopi`, `Non-Kopi`, `Makanan`, `Pastry` (48dp touch height).
  - Adaptive `LazyVerticalGrid(columns = GridCells.Adaptive(180.dp))` — renders 3–4 columns on 1280dp tablet, 2 columns on Compact.
  - Each product card shows: crisp vector menu visual, name, tabular IDR price, stock badge (icon + text: `Tersisa 3` in tertiary, `Habis` disabled in error), and active cart quantity pill.
  - Tapping a configurable item opens an M3 **Modifier Dialog** (Suhu: Es/Panas, Ukuran: Regular/Large, Level Gula, Tambahan Topping) with instant price recalculation.
- **Supporting Pane (right, `380dp`):**
  - Header: Order number (`#KSR-0148`) + M3 `SingleChoiceSegmentedButtonRow` (`Dine-In` / `Takeaway`) + Table chip (`Meja 04`).
  - Scrollable item list with `48×48dp` `-` / `+` stepper buttons, modifier summary, and swipe/button delete.
  - Empty state: clear prompt (`Keranjang masih kosong. Pilih menu di sebelah kiri untuk memulai pesanan.`).
  - Sticky footer: Subtotal, Diskon (optional promo chip), PB1 10%, bold **Total**, and 56dp primary pill CTA **`Bayar Rp …`** (disabled when cart empty) + secondary tonal `Simpan Draft`.

### Page 3 — Pembayaran / Checkout & Preview Struk
- **Layout:** 2-pane split (`58%` payment controls / `42%` live receipt preview) with top back arrow returning safely to Kasir without losing cart state.
- **Leading Pane:**
  - Total due hero (`Total Tagihan: Rp 126.500`).
  - M3 Payment Method cards (`48dp+` height, radio + icon + label): **Tunai**, **QRIS**, **Kartu Debit/Kredit**, **Split Bill**.
  - **Tunai mode:** Quick-amount chips (`Uang Pas`, `Rp 130.000`, `Rp 150.000`, `Rp 200.000`), cash input field, live **Kembalian** calculation (or `Kurang Rp …` warning), and tactile numpad.
  - **QRIS mode:** High-contrast QR container, 05:00 countdown timer, explicit `Menunggu Pembayaran…` status badge (never shows success while pending), and `Cek Status` button.
- **Trailing Pane:**
  - Authentic digital thermal receipt preview (outlet header, order #, items, PB1 10%, payment method, cash & change).
  - Sticky bottom primary CTA: **`Selesaikan & Cetak Struk`**.
- **Success State:** Quiet, crisp confirmation dialog/overlay (no confetti) with Kembalian amount prominently displayed, `Cetak Ulang Struk`, and primary `Transaksi Baru`.

### Page 4 — Riwayat Transaksi (`ListDetailSceneStrategy`)
- **List Pane (`42%`):**
  - Search by order number / customer + Status `FilterChip`s (`Semua`, `Lunas`, `Pending`, `Batal`).
  - List items show order ID, timestamp, item count, total (tabular), and status pill (icon + text — never color alone).
- **Detail Pane (`58%`):**
  - No back button when displayed side-by-side (`ListDetailSceneStrategy`).
  - Order header, cashier name, payment method badge, full line-item breakdown, tax, and total.
  - Actions: Tonal `Cetak Ulang Struk` and Outlined destructive `Batalkan & Refund` (opens explicit confirmation dialog: `"Batalkan Pesanan #KSR-0147 (Rp 82.500)?"`).

### Page 5 — Manajemen Produk / Stok & Tutup Shift
- **2-Pane Operational Layout:**
  - **Leading Pane (Manajemen Produk & Stok):** Search + category filter + list of menu items with stock count, low-stock badge (`Menipis`), quick `-`/`+` stock restock buttons, and M3 `Switch` for instant `Tersedia / Habis` toggle (immediately reflected in Kasir).
  - **Trailing Pane (Ringkasan & Tutup Shift):** Shift metadata (`Shift Pagi • 07:00 – 15:00 • Rina Sari`), financial breakdown (`Modal Awal`, `Penjualan Tunai`, `Penjualan QRIS & Kartu`, `Total Penjualan`, `Ekspektasi Uang di Laci`), input `Uang Tunai Aktual`, automatic `Selisih Kas` indicator (Sesuai / Kurang / Lebih with icon + text), and protected primary CTA `Tutup Shift & Cetak Laporan`.

---

## 5. Android Compose & State Preservation Mapping

- **Navigation:** `NavigationSuiteScaffold` + Jetpack Navigation 3 (`NavDisplay` with `rememberListDetailSceneStrategy()` and `rememberSupportingPaneSceneStrategy()`). Do **not** use deprecated `ListDetailPaneScaffold` or `SupportingPaneScaffold`.
- **State Preservation:**
  - Never lock `android:screenOrientation` or add `android:configChanges` in `AndroidManifest.xml`.
  - Persist cart items, PIN draft, search query, active filter, and cash input with `rememberSaveable` (using custom `Saver` or `@Serializable` + `rememberSerializable`).
  - Use `rememberLazyGridState()` and `rememberLazyListState()` for scroll preservation across rotation/multitasking.
- **Edge-to-Edge & Input:**
  - `WindowInsets.safeDrawing` padding on top bars, rail, and bottom CTAs so nothing sits under Android status bar, display cutouts, or gesture/3-button navigation bar.
  - Full keyboard traversal (`Tab`, `Enter`, `Esc`) and hardware barcode scanner input support on SearchBar.
- **Reduced Motion:** Honor `prefers-reduced-motion` / Android "Remove animations" with instant cuts or 120ms opacity crossfades.
