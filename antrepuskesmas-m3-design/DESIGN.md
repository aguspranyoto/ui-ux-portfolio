# AntrePuskesmas — Android Mobile Material Design 3 Specification

**Reading this as:** Public healthcare online queuing app for Indonesian BPJS Kesehatan patients (including elderly users and family caregivers) accessing their registered Faskes 1 Puskesmas on compact Android phones (`360×800dp` portrait), with a calm, high-accessibility Material Design 3 interface.

**Inferences locked:** Light Mode default with accessible Dark Mode support, natural Bahasa Indonesia throughout, single-hand thumb-friendly portrait layout (`360×800dp`), offline-cached digital queue ticket, and explicit confirmation before destructive cancellation.

---

## 1. Information Architecture & Navigation

Built for **Android Mobile (Material Design 3, `360×800dp`)** with a 3-tab Material 3 Bottom Navigation Bar:

1. **Beranda** (`home`) — BPJS membership status, registered Faskes 1 hours, primary CTA to take a queue number, active queue summary, and daily service schedule.
2. **Antrean** (`confirmation_number`) — Live digital boarding-pass queue ticket with offline cache indicator, current serving number comparison, QR check-in code, and protected cancellation.
3. **Profil** (`person`) — Virtual BPJS Kesehatan card preview, 1 KK family member management (`Anggota Keluarga`), and visit history (`Riwayat Kunjungan`).

**Modal / Pushed Flows (Bottom Bar hidden during focused tasks):**
- **Screen 1 — Login Akun BPJS:** Entry flow prior to authentication.
- **Screen 3 — Pilih Poli & Jadwal:** Step 1 of booking flow (`Ambil Antrean`) with back navigation to Beranda.
- **Screen 4 — Konfirmasi Antrean:** Step 2 of booking flow with back navigation to Pilih Poli & Jadwal.

### Signature Element
**Digital Boarding-Pass Queue Ticket (Screen 5):** A high-contrast, offline-ready medical pass with a perforated horizontal tear-line dividing the oversized tabular queue number (`A-019`) and live serving comparison (`Sedang Dilayani: A-012` vs `Estimasi Tunggu: ±25 Menit`) from the dedicated QR Check-in zone (`Tunjukkan QR ini ke mesin anjungan atau loket Puskesmas`). Designed to be read at arm's length by elderly patients and scanned cleanly under bright clinic lighting.

---

## 2. Material Design 3 Color System & Contrast Verification

Calm Medical Teal & Soft Mint palette tailored for public healthcare trust and elderly legibility. Every text/surface pairing is verified against WCAG 2.1 AA (`≥ 4.5:1` for body text, `≥ 3:1` for large text and UI boundaries).

| Token Role | Light Mode | Dark Mode | Contrast Verification |
| --- | --- | --- | --- |
| `primary` (Medical Teal) | `#0D9488` | `#2DD4BF` | Light: `#FFFFFF` on `#0D9488` = **3.74:1** (large/bold CTA ≥16px 700; use `primary-text` `#0F766E` for 14sp text on white = **5.41:1**) |
| `primary-dark` / `primary-text` | `#0F766E` | `#5EEAD4` | Light: `#0F766E` on `#FFFFFF` = **5.41:1** (AA); `#FFFFFF` on `#0F766E` = **5.41:1** |
| `on-primary` | `#FFFFFF` | `#042F2E` | Dark: `#042F2E` on `#2DD4BF` = **10.7:1** (AAA) |
| `secondary-container` (Soft Mint) | `#CCFBF1` | `#134E4A` | Light: `#115E59` on `#CCFBF1` = **7.18:1** (AAA) |
| `on-secondary-container` | `#115E59` | `#CCFBF1` | Dark: `#CCFBF1` on `#134E4A` = **8.9:1** (AAA) |
| `background` (Off-White) | `#F8FAFC` | `#0B1315` | — |
| `surface` (Pure White) | `#FFFFFF` | `#111C1F` | Primary cards, inputs, bottom nav |
| `surface-variant` | `#F1F5F9` | `#19272B` | Subtle inset panels, disabled cards |
| `on-surface` (Dark Text) | `#0F172A` | `#F1F5F9` | Light: `#0F172A` on `#FFFFFF` = **17.9:1** (AAA); on `#F8FAFC` = **17.1:1** |
| `on-surface-variant` (Muted Slate) | `#475569` | `#94A3B8` | Light: `#475569` on `#FFFFFF` = **7.58:1** (AAA); on `#F8FAFC` = **7.25:1** |
| `outline` | `#94A3B8` | `#475569` | Form field borders (`≥ 3:1` focus uses `#0D9488`) |
| `outline-variant` | `#E2E8F0` | `#24363B` | Card borders & hairline dividers |
| `warning` (Amber) | `#B45309` | `#FBBF24` | Light: `#92400E` on `#FEF3C7` = **7.1:1** (AA/AAA); accent `#D97706` |
| `warning-container` | `#FEF3C7` | `#451A03` | Low-quota badges (`Tersisa 3 kuota`), check-in notices |
| `error` (Red) | `#DC2626` | `#F87171` | Light: `#DC2626` on `#FFFFFF` = **4.83:1** (AA); `#991B1B` on `#FEE2E2` = **7.6:1** |
| `error-container` | `#FEE2E2` | `#450A0A` | Full-quota badges (`Kuota Penuh`), destructive dialogs |
| `success` | `#15803D` | `#4ADE80` | Light: `#166534` on `#DCFCE7` = **6.8:1** (`Selesai` / `BPJS Aktif` badges) |

---

## 3. Typography, Accessibility & Shape

- **Font Family:** `Plus Jakarta Sans` (with `Roboto` and system sans fallback). `font-variant-numeric: tabular-nums` enforced on all queue numbers (`A-019`, `A-012`), BPJS card numbers, times, and quota counts.
- **Type Scale (`sp`):**
  - `display-queue`: `48px` / `54px`, Weight `800` (Ticket number `A-019`)
  - `headline-small`: `22px` / `28px`, Weight `700` (Screen headings, greeting)
  - `title-medium`: `16px` / `22px`, Weight `700` (Card titles, clinic names)
  - `title-small`: `15px` / `20px`, Weight `600` (Section labels, patient chips)
  - `body-medium`: `14px` / `20px`, Weight `400` (Minimum body size, descriptions, helper text)
  - `label-large`: `15px` / `20px`, Weight `600` (Primary buttons, sticky CTAs)
  - `label-medium`: `12px` / `16px`, Weight `600` (Status pills, bottom nav labels — always paired with icons)
- **Elderly-Friendly Scaling:** Includes a `Teks Besar (Lansia)` mode in the prototype that scales base typography by ~15% and reflows cards without clipping.
- **Touch Targets:** Minimum `48×48dp` on all buttons, back arrows, eye-toggle icons, chips, and bottom navigation tabs; `52–56dp` height on primary full-width CTAs. Minimum `8dp` spacing between adjacent controls.
- **Shape (Concentric Radius):**
  - Cards & modals: `16px` (`radius-lg`)
  - Inner inset boxes & inputs: `12px` (`radius-md`)
  - Chips, pills & primary CTAs: `999px` (`radius-full`) or `14px` rounded buttons
- **Status Honesty:** Never uses color alone — every status (`BPJS Aktif`, `Tersisa 3 kuota`, `Kuota Penuh`, `Tersimpan Offline`, `Belum Check-in di Lokasi`, `Selesai`) pairs a distinct icon with explicit Indonesian text.

---

## 4. Core User Flow (6 Screens)

1. **Login Screen (`Login Akun BPJS`)**: Brand mark "AntrePuskesmas", badge "Terintegrasi JKN / BPJS Kesehatan", helper text, Email BPJS & Kata Sandi inputs (with show/hide toggle), "Lupa kata sandi?" link, full-width "Masuk" CTA, and automatic Faskes 1 sync footer.
2. **Home Screen (`Beranda`)**: Greeting "Halo, Budi Santoso", BPJS Aktif card with card number + Faskes 1 (`Puskesmas Kecamatan Tebet`) + hours (`Buka: 07.30 - 15.00 WIB`), prominent hero CTA card "Ambil Antrean Online", active queue summary card (`Antrean Hari Ini: A-019 • Poli Umum • Estimasi 25 menit`), and "Jadwal Layanan Hari Ini".
3. **Select Clinic & Schedule (`Pilih Poli & Jadwal`)**: Back top bar "Ambil Antrean", Section 1 "Pilih Pasien" (`Budi Santoso (Diri Sendiri)` selected, `Siti Aminah (Ibu - 1 KK)`), Section 2 Date chips (`Hari Ini, 6 Des`, `Besok, 7 Des`) & Session pills (`Sesi Pagi 08.00-11.30`, `Sesi Siang 13.00-15.00`), Section 3 clinic cards (`Poli Umum` 8 kuota, `Poli Gigi` 3 kuota amber, `Poli KIA (Ibu & Anak)` 6 kuota, `Poli Lansia` disabled red `Kuota Penuh` with inline `Cek Jadwal Besok` link), sticky bottom "Lanjut".
4. **Queue Confirmation (`Konfirmasi Antrean`)**: Top bar "Konfirmasi Antrean", summary card with label-value rows (Nama Pasien, Nomor BPJS, Faskes, Poli Tujuan, Tanggal & Sesi), optional multiline "Keluhan Singkat (Opsional)", check-in reminder notice box, sticky primary CTA "Konfirmasi & Ambil Nomor".
5. **Live Queue Ticket (`Tiket & Live Queue`)**: Top bar "Tiket Antrean" + "Tersimpan Offline" badge, digital boarding-pass card with oversized `A-019`, `Poli Umum • Budi Santoso`, live comparison (`Sedang Dilayani: A-012`, `Estimasi Tunggu: ±25 Menit`), perforated divider, `Belum Check-in di Lokasi` badge, crisp QR Code + check-in instruction, and bottom outlined danger button `Batalkan Antrean` with confirmation dialog.
6. **History & Profile (`Riwayat & Profil`)**: Virtual BPJS card preview (`Budi Santoso • BPJS Aktif • Kelas 2`), `Anggota Keluarga (1 KK)` with 2 members and `+ Tambah` action, `Riwayat Kunjungan` with 2 completed visits and green `Selesai` badges, and Bottom Navigation Bar.
