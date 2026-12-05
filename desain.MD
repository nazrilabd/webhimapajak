# Spesifikasi Desain Sistem & UI/UX (`desain.MD`)
## Portal Resmi & Admin Control Panel HIMA Perpajakan UIMANDIRI

---

## 1. Filosofi Visual & Identitas Brand

Sistem antarmuka **HIMA Perpajakan UIMANDIRI** dirancang untuk memadukan wibawa institusi akademik perpajakan dengan kemudahan akses modern berbasis web (*mobile-first*).

### 1.1 Pilar Desain
1. **Otoritas & Kepercayaan Fiskal**: Dominasi warna **Navy (`#002B5C`)** merepresentasikan profesionalisme, kepastian hukum, dan integritas tata kelola.
2. **Keterbukaan & Sorotan Aksi**: Warna **Kuning Emas (`#F5C400`)** digunakan secara selektif untuk *Call-to-Action* (CTA), indikator navigasi aktif, dan angka saldo kas agar pengguna langsung menemukan elemen penting.
3. **Kejelasan Data (Data-Dense yet Clean)**: Penggunaan *rounded card* (`rounded-2xl` / `rounded-3xl`), border halus (`border-slate-200`), dan badge status semantik membuat data keuangan, struktur organisasi, dan direktori mahasiswa cepat dipindai.
4. **Responsivitas Tanpa Kompromi**: Antarmuka beradaptasi mulus dari layar ponsel sempit (`360px`) hingga monitor desktop lebar (`1440px+`) tanpa *horizontal overflow*.

---

## 2. Sistem Warna (Color Tokens)

### 2.1 Warna Brand (Tailwind `tailwind.config.theme.extend.colors.brand`)
| Token Tailwind | Kode Hex | Peran & Konteks Penggunaan |
|---|---|---|
| `brand-navy` | `#002B5C` | Latar hero, header navbar, tombol utama sekunder, teks judul utama (`H1`–`H3`), header tabel cetak. |
| `brand-navyLight` | `#083d7c` | State `:hover` tombol navy, gradasi kartu banner hero, aksen border hero. |
| `brand-navyDark` | `#001b3b` / `#001e40` | Top info bar, latar sidebar admin, latar footer portal publik, dropdown menu. |
| `brand-yellow` | `#F5C400` | Tombol CTA primer (`Simpan`, `Catat Transaksi`, `Transparansi Kas`), item aktif sidebar admin, indikator menu aktif navbar, ikon sorotan. |
| `brand-yellowHover` | `#e0b300` | State `:hover` tombol CTA kuning dan tautan judul berita. |
| `brand-yellowLight` | `#fff9e6` | Latar lembut untuk kotak sorotan dan badge informasi. |

### 2.2 Warna Semantik & Status
| Kategori | Kelas Tailwind | Penggunaan |
|---|---|---|
| **Positif / Pemasukan / Aktif** | `bg-emerald-50`, `bg-emerald-100`, `text-emerald-600`, `text-emerald-800` | Nominal pemasukan kas, status `Mahasiswa Aktif`, status proker `Selesai`, badge `Published`, status online. |
| **Negatif / Pengeluaran / Hapus** | `bg-rose-50`, `bg-rose-100`, `text-rose-600`, `text-rose-800` | Nominal pengeluaran kas, tombol hapus, tombol ganti password, alert error login. |
| **Informasi / Alumni / Edit** | `bg-blue-50`, `bg-blue-100`, `text-blue-600`, `text-blue-900` | Status `Alumni`, kategori berita, status proker `Berjalan`, tombol aksi edit. |
| **Partisipasi / Aspirasi / Kategori** | `bg-purple-50`, `bg-purple-100`, `text-purple-700`, `text-purple-900` | Modul aspirasi anonim, badge `Google Form Style`, kategori formulir & berita. |
| **Netral & Permukaan** | `bg-slate-50`, `bg-slate-100`, `bg-white`, `border-slate-200`, `text-slate-600` | Latar kanvas halaman (`slate-50` publik, `slate-100` admin), permukaan kartu (`white`), teks sekunder. |

---

## 3. Tipografi & Skala Teks

### 3.1 Font Family
- **Primary Sans-Serif**: `"Plus Jakarta Sans", sans-serif` dimuat melalui Google Fonts dengan variasi bobot `300, 400, 500, 600, 700, 800, 900`.
- **Monospace**: Font monospace default sistem (`font-mono`) khusus untuk **NIM mahasiswa**, **nominal uang (`Rp`)**, **username**, dan **URL eksternal**.

### 3.2 Skala Tipografi Responsif
| Elemen | Ukuran Mobile | Ukuran Tablet/Desktop | Bobot & Tracking |
|---|---|---|---|
| **Hero H1 (Beranda)** | `text-3xl` (30px) | `sm:text-5xl lg:text-6xl` | `font-black tracking-tight leading-tight` |
| **Page Banner H1** | `text-2xl` (24px) | `sm:text-4xl` | `font-black` |
| **Section H2** | `text-xl` (20px) | `sm:text-3xl` | `font-black text-brand-navy` |
| **Card Title H3/H4** | `text-sm` / `text-base` | `sm:text-lg` | `font-bold` / `font-black` |
| **Body Copy** | `text-xs` (12px) | `sm:text-sm` / `sm:text-base` | `leading-relaxed text-slate-600` |
| **Micro Label / Badge** | `text-[10px]` / `text-[11px]` | `text-[10px]` / `text-[11px]` | `font-bold uppercase tracking-wider` |

---

## 4. Pola Visual & Efek Khusus

### 4.1 Hero Pattern (`.hero-pattern`)
Digunakan pada section hero beranda dan halaman login (`templates/base.html`, `templates/login.html`):
- Warna dasar `#002B5C`
- Lapisan dua `radial-gradient` berukuran `40px x 40px` dengan titik kuning transparan (`rgba(245, 196, 0, 0.15)`) dan titik putih transparan (`rgba(255, 255, 255, 0.08)`).
- Dilengkapi elemen *decorative blur blob* (`rounded-full blur-3xl pointer-events-none`) untuk kedalaman visual tanpa mengganggu keterbacaan teks.

### 4.2 Floating WhatsApp Pulse (`.wa-float-btn`)
Tombol akses cepat WhatsApp di pojok kanan bawah (`fixed bottom-4 right-4 sm:bottom-6 sm:right-6`) menggunakan animasi `@keyframes pulseGlow` berwarna hijau WhatsApp (`rgba(37, 211, 102, 0.6)`).

### 4.3 Custom Scrollbar
Pada area admin (`templates/admin/base.html`), scrollbar diperhalus dengan lebar `6px`, track `#f1f5f9`, dan thumb `#cbd5e1` (`rounded-radius: 4px`).

---

## 5. Arsitektur Komponen Portal Publik

### 5.1 Struktur Shell (`templates/base.html`)
- `body`: `bg-slate-50 text-slate-800 flex flex-col min-h-screen overflow-x-hidden`
- `main`: `flex-grow overflow-x-hidden`
- Menyertakan modal global: Detail Mahasiswa (`#modal-member-detail`), Detail Berita Fallback, Pratinjau Bukti Kuitansi (`#modal-receipt`), dan Pratinjau Gambar Galeri.

### 5.2 Navbar (`templates/components/navbar.html`)
- **Top Bar**: Menampilkan badge nama organisasi di kiri dan nomor WhatsApp sekretariat di kanan.
- **Main Header (`sticky top-0 z-40`)**:
  - **Brand Logo**: Container `min-w-0 pr-2` dengan `truncate` pada nama organisasi & tagline sehingga tidak mendorong tombol hamburger pada layar 360px.
  - **Navigasi Desktop (`hidden lg:flex`)**:
    - `Beranda`
    - Dropdown `Tentang` (`Profil & Visi Misi`, `Struktur Kepengurusan`, `Data Mahasiswa Seluruh Pajak`, `Arsip Riwayat Periode`)
    - `Program Kerja`
    - Tombol sorotan `Transparansi Kas` (border & latar kuning transparan)
    - Dropdown `Publikasi` (`Berita & Pengumuman`, `Galeri Dokumentasi`)
    - Dropdown `Layanan` (`Formulir Online`, `Kotak Aspirasi`, `Kontak`)
  - **Drawer Mobile**: Menu geser vertikal yang aktif melalui tombol hamburger di layar `< lg`.

### 5.3 Halaman Beranda (`templates/pages/beranda.html`)
1. **Hero 12-Kolom (`lg:grid-cols-12`)**:
   - Kiri (`lg:col-span-7`): Badge periode dinamis, H1 dinamis, deskripsi dinamis, 3 tombol CTA (`w-full sm:w-auto`), dan 3 mini feature badge.
   - Kanan (`lg:col-span-5`): Kartu gambar banner rasio `4:3` (`aspect-[4/3]`) dengan overlay gradasi gelap di bawah (`from-brand-navy/95`) serta kartu saldo kas (`mt-3 sm:mt-0 sm:absolute sm:-bottom-6 sm:-left-4`).
2. **Counter Statistik (`-mt-6 sm:-mt-10`)**: Grid 4 kartu interaktif (`grid-cols-1 sm:grid-cols-2 md:grid-cols-4`).
3. **Sambutan Ketua**: Kartu putih 2 kolom (`lg:col-span-4` foto berbingkai `border-4 border-brand-yellow` + `lg:col-span-8` sambutan).
4. **Agenda Kegiatan (3 Kartu Proker)**: Grid `md:grid-cols-3` terhubung ke 3 program kerja terbaru.
5. **Banner Transparansi Anggaran**: Kartu gradasi navy gelap (`from-brand-navy to-brand-navyDark`) dengan 3 kotak ringkasan real-time (`grid-cols-1 sm:grid-cols-3`).
6. **Berita Terbaru**: Grid `md:grid-cols-3` menampilkan 3 artikel terbaru.

### 5.4 Halaman Struktur Organisasi (`templates/pages/struktur.html`)
- **Kontrol Atas**: Tombol switch `Bagan Pohon` vs `Daftar Kartu`, dropdown pemilih periode (`w-full sm:w-auto max-w-full`), dan tombol kontrol zoom bagan (`-`, `100%`, `+`).
- **Bagan Pohon (`#section-bagan-tree`)**: Container `overflow-x-auto` dengan hierarki bertingkat (Pucuk Pimpinan → BPH/Level menengah → Kepala Divisi & Staf) beserta garis konektor CSS.

---

## 6. Arsitektur Komponen Admin Dashboard

### 6.1 Shell Admin (`templates/admin/base.html`)
- **Desktop**: Sidebar kiri tetap (`w-72 bg-brand-navyDark`) + area konten kanan (`flex-1 flex flex-col min-w-0 overflow-hidden`).
- **Mobile**:
  - Sidebar menjadi drawer (`fixed inset-y-0 left-0 z-50 -translate-x-full`) dengan backdrop blur.
  - Bottom Quick Navigation Bar (`templates/admin/components/mobile_nav.html`) untuk akses cepat menu utama di HP.

### 6.2 Header Admin (`templates/admin/components/header.html`)
- Kiri: Tombol hamburger mobile + judul halaman aktif (`#page-title-heading`).
- Kanan: Badge role pengguna (`request.user`), tombol cepat `Web Publik`, dan **User Profile Pill** (inisial avatar + nama lengkap/username + role `Super Admin` / `Staff Pengurus`) yang tertaut ke `/admin-dashboard/profil/#akun-admin`.

### 6.3 Pola Halaman Manajemen & Modal CRUD
- **Header Modul**: Kartu putih `rounded-2xl` berisi judul, deskripsi singkat, dan tombol aksi utama (`bg-brand-yellow text-brand-navy font-black`).
- **Filter & Search Bar**: Input pencarian dengan ikon kaca pembesar di kiri (`pl-8` / `pl-10`) dan tombol filter pill (`bg-brand-navy text-white` untuk aktif).
- **Modal Dialog**:
  - Backdrop `fixed inset-0 bg-slate-900/60 backdrop-blur-sm z-50 flex items-center justify-center p-4`.
  - Box modal `bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl relative max-h-[90vh] overflow-y-auto`.

---

## 7. Standar Responsivitas Mobile (`360px`–`767px`)

Untuk menjamin seluruh halaman ramah di layar HP lebar maupun sempit, pola berikut diterapkan secara konsisten:
1. **Dual-View Data Table**:
   - Setiap tabel dengan >= 4 kolom (Buku Kas, Program Kerja, Data Mahasiswa) menggunakan pola:
     - **Mobile Card List (`md:hidden divide-y divide-slate-100`)**: Menampilkan informasi utama secara vertikal (badge status di kanan atas, nominal/judul tegas, dan tombol aksi rapi di kanan bawah).
     - **Desktop Table (`hidden md:block overflow-x-auto`)**: Menampilkan tabel penuh untuk layar tablet/desktop.
2. **Pencegahan Overflow Teks & Elemen**:
   - Gunakan `min-w-0` pada child flex/grid dan `break-words` atau `break-all` (khusus email/URL).
   - Hindari posisi `absolute` dengan margin negatif (`-left-4`) di viewport mobile; aktifkan hanya pada breakpoint `sm:` ke atas.
   - Pastikan `<select>` dan `<input>` menggunakan `w-full sm:w-auto max-w-full`.
3. **Spacing Adaptif**:
   - Padding hero: `py-10 sm:py-14` (atau `py-12 sm:py-20` di beranda).
   - Padding kartu: `p-4 sm:p-6` atau `p-5 sm:p-10`.
   - Grid kolom: selalu mulai dari `grid-cols-1` pada mobile sebelum naik ke `sm:grid-cols-2` / `lg:grid-cols-3` / `lg:grid-cols-4`.
