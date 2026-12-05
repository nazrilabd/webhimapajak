# Riwayat Prompt & Hasil AI Agent — 40 Tahap Pengembangan (`PROMPTS.MD`)
## Portal Resmi & Admin Dashboard HIMA Perpajakan UIMANDIRI

Dokumen ini berisi catatan kronologis **40 Prompt & Hasil Eksekusi AI Agent** dari awal perancangan hingga finalisasi produksi aplikasi web **HIMA Perpajakan UIMANDIRI** (`Django 5.2.8` + `Neon PostgreSQL` + `Cloudinary` + `Tailwind CSS`).

---

## Fase 1 — Inisialisasi Proyek, Infrastruktur & Model Database (Prompt 1–8)

### Prompt 1: Inisialisasi Proyek Django & Virtual Environment
> **Prompt:** "Buatkan struktur proyek Django baru bernama `config` dan aplikasi utama `core`, lengkap dengan `.env.example`, `.gitignore`, dan `requirements.txt` untuk Django 5.2, PostgreSQL, Cloudinary, WhiteNoise, dan Gunicorn."

**Hasil AI Agent:**
- Membuat kerangka proyek `config/settings.py`, `config/urls.py`, `config/wsgi.py`, `config/asgi.py`, dan app `core/`.
- Menyusun `requirements.txt` berisi `django==5.2.8`, `psycopg2-binary==2.9.11`, `dj-database-url==3.0.1`, `cloudinary==1.47.0`, `django-cloudinary-storage==0.3.0`, `python-dotenv==1.0.1`, `whitenoise==6.11.0`, `pillow==11.0.0`, dan `gunicorn==23.0.0`.

### Prompt 2: Konfigurasi Neon PostgreSQL, Cloudinary & Deployment Vercel/Railway
> **Prompt:** "Hubungkan `config/settings.py` ke Neon PostgreSQL via `DATABASE_URL` dari `.env`, aktifkan `django-cloudinary-storage` untuk `MEDIA_URL`, `WhiteNoise` untuk `STATIC_ROOT`, serta buat `vercel.json`, `build_files.sh`, `Procfile`, dan `runtime.txt`."

**Hasil AI Agent:**
- Mengonfigurasi `DATABASES` menggunakan `dj_database_url.config()` dengan fallback SQLite lokal.
- Mengatur `DEFAULT_FILE_STORAGE` ke Cloudinary dan middleware `WhiteNoiseMiddleware`.
- Menyiapkan `vercel.json`, `build_files.sh`, `Procfile`, dan `runtime.txt`.

### Prompt 3: Model Profil Organisasi & Context Processor Global
> **Prompt:** "Buat model `OrganizationProfile` di `core/models.py` untuk menyimpan nama organisasi, tagline, deskripsi, visi, misi, sejarah, makna lambang, nama & foto ketua, periode aktif, logo, serta kontak resmi. Buat context processor global agar variabel `profile` otomatis tersedia di semua template."

**Hasil AI Agent:**
- Membuat model `OrganizationProfile` beserta helper `get_foto_ketua()` dan `get_logo()`.
- Membuat `core/context_processors.py` (`organization_context`) dan mendaftarkannya di `TEMPLATES[0]['OPTIONS']['context_processors']`.

### Prompt 4: Model Struktur Organisasi & Arsip Periode
> **Prompt:** "Buat model `ArsipPeriode` dan `PengurusStruktur` di `core/models.py` agar setiap periode kabinet menyimpan informasi SK Rektor, BPH inti, dan daftar pengurus dengan relasi `ForeignKey` serta urutan tampil."

**Hasil AI Agent:**
- Menambahkan `ArsipPeriode` (tahun periode, nama kabinet, masa bakti, SK Rektor, BPH inti, status aktif) dan `PengurusStruktur` (relasi `periode`, jabatan, divisi, NIM, bio, foto, urutan).

### Prompt 5: Model Data Mahasiswa, Program Kerja & Buku Kas
> **Prompt:** "Buat model `Anggota` (data mahasiswa aktif & alumni Prodi Perpajakan), `ProgramKerja` (divisi, status Terjadwal/Berjalan/Selesai, waktu, lokasi, banner), dan `TransaksiKas` (jenis MASUK/KELUAR, kategori, nominal, tanggal, keterangan, PJ, bukti kuitansi)."

**Hasil AI Agent:**
- Mengimplementasikan `Anggota`, `ProgramKerja` (dengan `get_banner()`), dan `TransaksiKas` (dengan `get_bukti()` dan `DecimalField(max_digits=14, decimal_places=0)`).

### Prompt 6: Model Formulir Dinamis, Aspirasi, Berita & Galeri
> **Prompt:** "Buat model `FormulirOnline` & `ResponFormulir` dengan skema pertanyaan JSON dinamis, `AspirasiMahasiswa`, `Berita` (dengan auto-slug), `GaleriKegiatan`, dan `PesanKontak`."

**Hasil AI Agent:**
- Membuat `FormulirOnline` dengan `get_questions()`, `ResponFormulir`, `AspirasiMahasiswa`, `Berita` dengan slug unik otomatis, `GaleriKegiatan`, dan `PesanKontak`.

### Prompt 7: Model Sertifikat Digital, Presensi & Audit Log
> **Prompt:** "Tambahkan model `SertifikatDigital`, `PresensiDigital`, dan `AuditLog` di `core/models.py` serta daftarkan seluruh model ke `core/admin.py`."

**Hasil AI Agent:**
- Menambahkan `SertifikatDigital`, `PresensiDigital`, dan `AuditLog` (aktor, aksi, detail, IP address, timestamp) serta registrasi di `core/admin.py`.

### Prompt 8: Management Command `seed_data.py` & Migrasi Awal
> **Prompt:** "Buatkan command `python manage.py seed_data` untuk mengisi data awal akun pengurus (`ketua`, `bendahara`, `sekretaris`, `admin`), profil organisasi, pengurus, mahasiswa, proker, transaksi kas, berita, dan galeri."

**Hasil AI Agent:**
- Membuat `core/management/commands/seed_data.py`, menjalankan `makemigrations` dan `migrate`, serta melakukan seeding data awal.

---

## Fase 2 — Portal Publik & Design System (Prompt 9–18)

### Prompt 9: Template Base, Konfigurasi Tailwind & Pola Visual
> **Prompt:** "Buat `templates/base.html` dengan Tailwind CSS CDN, token warna `brand.navy` (`#002B5C`) dan `brand.yellow` (`#F5C400`), Google Font `Plus Jakarta Sans`, Font Awesome `6.4.0`, `.hero-pattern`, tombol WhatsApp mengambang, dan modal global."

**Hasil AI Agent:**
- Membuat `templates/base.html` lengkap dengan tema Tailwind kustom, CSS animasi `.wa-float-btn`, modal detail mahasiswa, dan modal pratinjau kuitansi/gambar.

### Prompt 10: Komponen Navbar & Footer Dinamis
> **Prompt:** "Buat `templates/components/navbar.html` dengan top bar kontak, logo dinamis dari `profile`, dropdown desktop (`Tentang`, `Publikasi`, `Layanan`), tombol sorotan `Transparansi Kas`, drawer menu mobile, serta `templates/components/footer.html`."

**Hasil AI Agent:**
- Membuat `navbar.html` dengan highlight menu aktif berbasis `request.resolver_match.url_name` dan drawer mobile, serta `footer.html` dengan tautan cepat dan tombol akses Portal Pengurus.

### Prompt 11: Halaman Beranda Publik (`/`)
> **Prompt:** "Buat `home_view` dan `templates/pages/beranda.html` yang menampilkan hero section, kartu saldo kas, 4 counter statistik mahasiswa & transparansi, sambutan ketua umum, kartu program kerja, highlight kas, dan 3 berita terbaru."

**Hasil AI Agent:**
- Mengimplementasikan `home_view` di `core/views.py` dan `templates/pages/beranda.html` dengan agregasi langsung dari database.

### Prompt 12: Halaman Profil Organisasi & Sejarah (`/profil/`)
> **Prompt:** "Buat `profil_view` dan `templates/pages/profil.html` untuk menampilkan sejarah pendirian, timeline milestone 2018–2026, kartu visi & misi, serta makna lambang organisasi."

**Hasil AI Agent:**
- Membuat `templates/pages/profil.html` yang terhubung langsung dengan `OrganizationProfile`.

### Prompt 13: Halaman Struktur Kepengurusan & Bagan Pohon (`/struktur/`)
> **Prompt:** "Buat `struktur_view`, `struktur_divisi_detail_view`, `templates/pages/struktur.html`, dan `struktur_divisi_detail.html` yang mendukung mode Bagan Pohon (Org Chart) dengan tombol Zoom In/Out/Reset serta mode Daftar Kartu Pengurus."

**Hasil AI Agent:**
- Membangun tampilan bagan hierarki bertingkat, kontrol zoom interaktif, selector periode `?periode=`, dan halaman detail per divisi `/struktur/divisi/<kode>/`.

### Prompt 14: Halaman Data Mahasiswa Seluruh Pajak (`/mahasiswa/`)
> **Prompt:** "Buat `anggota_view` dan `templates/pages/anggota.html` dengan counter Mahasiswa Aktif vs Alumni, pencarian nama/NIM/angkatan secara live, filter tombol status, dan modal detail mahasiswa."

**Hasil AI Agent:**
- Mengimplementasikan `anggota_view` dan filter JavaScript `setMemberFilter()` + `filterMembers()` di `templates/pages/anggota.html`.

### Prompt 15: Halaman Arsip Periode & Program Kerja (`/arsip/`, `/proker/`)
> **Prompt:** "Buat `arsip_view` (`templates/pages/arsip.html`) untuk menelusuri riwayat kabinet dan pengurus per periode, serta `proker_view` (`templates/pages/proker.html`) untuk menampilkan seluruh agenda program kerja."

**Hasil AI Agent:**
- Membuat `templates/pages/arsip.html` dengan selector periode & pencarian pengurus, serta `templates/pages/proker.html` dengan badge divisi dan status kegiatan.

### Prompt 16: Halaman Transparansi Kas & Grafik Chart.js (`/transparansi-kas/`)
> **Prompt:** "Buat `anggaran_view` dan `templates/pages/anggaran.html` dengan 4 KPI keuangan, dua grafik Chart.js (Tren Arus Kas Bulanan & Alokasi Belanja), filter transaksi Masuk/Keluar, dan modal pratinjau bukti kuitansi."

**Hasil AI Agent:**
- Mengimplementasikan `anggaran_view` di `core/views.py` beserta integrasi Chart.js dan `filterKasTable()` di `templates/pages/anggaran.html`.

### Prompt 17: Halaman Berita, Detail Berita & Galeri (`/berita/`, `/galeri/`)
> **Prompt:** "Buat `berita_view`, `berita_detail_view`, dan `galeri_view` beserta template `berita.html`, `berita_detail.html` (mendukung slug & ID, plus tombol bagikan sosial media), dan `galeri.html`."

**Hasil AI Agent:**
- Membuat halaman daftar berita, detail artikel lengkap di `templates/berita_detail.html`, dan grid galeri dengan modal zoom foto.

### Prompt 18: Halaman Formulir Online, Aspirasi, Kritik Saran & Kontak
> **Prompt:** "Buat halaman `formulir.html`, `formulir_detail.html`, `aspirasi.html`, `kritik_saran_semua.html`, dan `kontak.html` beserta endpoint API publik `/api/formulir/submit/`, `/api/aspirasi/submit/`, dan `/api/kontak/submit/`."

**Hasil AI Agent:**
- Mengimplementasikan seluruh halaman layanan & partisipasi publik beserta endpoint JSON submission dan validasi server-side di `core/views.py`.

---

## Fase 3 — Admin Dashboard, Autentikasi & Modul CRUD Inti (Prompt 19–28)

### Prompt 19: Halaman Login Pengurus & Decorator `@admin_required`
> **Prompt:** "Buat `login_view`, `logout_view`, decorator `@admin_required`, dan `templates/login.html` dengan dukungan login menggunakan email atau username serta pencatatan ke `AuditLog`."

**Hasil AI Agent:**
- Mengimplementasikan autentikasi Django di `core/views.py`, redirect otomatis ke `/admin-dashboard/`, serta logging login/logout ke `AuditLog`.

### Prompt 20: Shell Admin Dashboard (`admin/base.html`, Sidebar, Header, Mobile Nav)
> **Prompt:** "Buat layout dasar Admin Dashboard dengan sidebar gelap (`#001b3b`), header top bar, mobile bottom navigation bar, toast notification box, dan helper `getCsrfToken()` di `static/js/admin.js`."

**Hasil AI Agent:**
- Membuat `templates/admin/base.html`, `components/sidebar.html`, `components/header.html`, `components/mobile_nav.html`, dan kerangka `static/js/admin.js`.

### Prompt 21: Halaman Statistik Utama Admin (`/admin-dashboard/`)
> **Prompt:** "Buat `admin_dashboard_view` dan `templates/admin/pages/dashboard.html` yang menampilkan 6 kartu KPI utama serta grafik Chart.js untuk respon formulir, aspirasi, arus kas, proker, dan demografi angkatan mahasiswa."

**Hasil AI Agent:**
- Menghitung statistik agregat di `get_admin_full_context()` dan merender grafik interaktif di `dashboard.html` + `admin.js`.

### Prompt 22: Modul Admin Buku Kas & Anggaran (`/admin-dashboard/anggaran/`)
> **Prompt:** "Buat halaman manajemen Buku Kas di `templates/admin/pages/anggaran.html` dengan 4 KPI kas, tabel transaksi, modal catat transaksi dengan upload bukti ke Cloudinary, serta endpoint tambah & hapus transaksi."

**Hasil AI Agent:**
- Membuat `admin_anggaran_view`, `admin_tambah_transaksi`, `admin_hapus_transaksi`, dan handler AJAX di `static/js/admin.js`.

### Prompt 23: Modul Admin Data Mahasiswa Pajak (`/admin-dashboard/anggota/`)
> **Prompt:** "Buat CRUD lengkap Data Mahasiswa & Alumni (tambah, edit, hapus) melalui `/admin-api/anggota/tambah/`, `/edit/<pk>/`, dan `/hapus/<pk>/` dengan validasi NIM unik."

**Hasil AI Agent:**
- Mengimplementasikan `admin_anggota_view`, endpoint CRUD anggota di `core/views.py`, modal tambah/edit di `templates/admin/pages/anggota.html`, dan fungsi AJAX di `admin.js`.

### Prompt 24: Modul Admin Program Kerja (`/admin-dashboard/proker/`)
> **Prompt:** "Buat CRUD lengkap Program Kerja (`/admin-dashboard/proker/`) beserta upload gambar banner kegiatan ke Cloudinary dan ubah status pelaksanaan."

**Hasil AI Agent:**
- Mengimplementasikan `admin_proker_view`, `admin_tambah_proker`, `admin_edit_proker`, `admin_hapus_proker`, dan modal tambah/edit di `templates/admin/pages/proker.html`.

### Prompt 25: Modul Admin Berita & Pengumuman (`/admin-dashboard/berita/`)
> **Prompt:** "Buat CRUD lengkap Berita & Pengumuman beserta modal tambah/edit artikel, upload gambar sampul, dan tombol pratinjau langsung ke halaman publik."

**Hasil AI Agent:**
- Mengimplementasikan `admin_berita_view`, `admin_tambah_berita`, `admin_edit_berita`, `admin_hapus_berita`, dan `templates/admin/pages/berita.html`.

### Prompt 26: Modul Admin Galeri & Arsip Kepengurusan
> **Prompt:** "Buat CRUD lengkap Galeri Dokumentasi (`/admin-dashboard/galeri/`) dan Arsip Kepengurusan (`/admin-dashboard/arsip/`) untuk mengelola foto kegiatan dan riwayat kabinet."

**Hasil AI Agent:**
- Mengimplementasikan endpoint CRUD galeri dan arsip beserta template `galeri.html` dan `arsip.html`.

### Prompt 27: Modul Admin Profil Organisasi (`/admin-dashboard/profil/`)
> **Prompt:** "Buat halaman `templates/admin/pages/profil.html` dan endpoint `admin_update_profil` untuk mengubah logo, foto ketua, nama organisasi, tagline, visi, misi, sejarah, sambutan ketua, dan kontak resmi."

**Hasil AI Agent:**
- Membuat form multi-card di `templates/admin/pages/profil.html` dan handler `handleUpdateProfilSubmit` di `admin.js`.

### Prompt 28: Modul Multi Admin & Audit Log Aktivitas
> **Prompt:** "Buat halaman `multi_admin.html` untuk menambah/menghapus akun pengelola (Staff Pengurus / Super Admin) dan halaman `audit_log.html` untuk memantau seluruh riwayat aktivitas sistem."

**Hasil AI Agent:**
- Mengimplementasikan `admin_users_view`, `admin_tambah_user`, `admin_hapus_user` (dengan proteksi agar tidak menghapus akun sendiri), serta `admin_audit_log_view`.

---

## Fase 4 — Fitur Lanjutan: Form Builder, Org Chart Dinamis & Kategori (Prompt 29–34)

### Prompt 29: Google Form-Style Question Builder (`/admin-dashboard/formulir/`)
> **Prompt:** "Upgrade modul Formulir Online agar admin bisa membuat pertanyaan dinamis (teks, textarea, radio, checkbox, select, file), memindah urutan pertanyaan, mengaktifkan/menonaktifkan form, dan membagikan link & QR Code."

**Hasil AI Agent:**
- Mengimplementasikan builder pertanyaan JSON di `static/js/admin.js`, generator QR Code (`openFormulirQrModal`), `admin_tambah_formulir`, `admin_edit_formulir`, `admin_toggle_formulir`, dan `admin_get_form_detail`.

### Prompt 30: Analitik Responden & Manajemen Kategori Formulir
> **Prompt:** "Tambahkan modal analitik jawaban responden per formulir di Admin Dashboard, serta fitur CRUD Kategori Formulir (`KategoriFormulir`)."

**Hasil AI Agent:**
- Menambahkan migrasi `0004`, model `KategoriFormulir`, endpoint `/admin-api/kategori-form/*`, dan modal analitik Chart.js `openFormAnalyticsModal()` di `admin.js`.

### Prompt 31: Builder Pertanyaan Form Aspirasi & Analitik Kepuasan
> **Prompt:** "Buat agar Form Aspirasi Mahasiswa dapat dikonfigurasi pertanyaannya dari Admin (`AspirasiFormConfig`), lengkap dengan tanggapan resmi admin, ubah status aspirasi, dan grafik analitik kepuasan."

**Hasil AI Agent:**
- Menambahkan `AspirasiFormConfig`, endpoint `admin_get_aspirasi_config`, `admin_simpan_aspirasi_config`, `admin_get_aspirasi_analytics`, `admin_update_aspirasi`, serta UI pengelolaannya di `templates/admin/pages/aspirasi.html`.

### Prompt 32: Manajemen Kategori Berita & Kategori Galeri Dinamis
> **Prompt:** "Tambahkan model `KategoriBerita` dan `KategoriGaleri` beserta modal CRUD kategori langsung di halaman Admin Berita dan Admin Galeri."

**Hasil AI Agent:**
- Menambahkan migrasi `0005`, endpoint `/admin-api/kategori-berita/*` dan `/admin-api/kategori-galeri/*`, serta modal kelola kategori di `berita.html` dan `galeri.html`.

### Prompt 33: Hierarki Bagan Struktur Dinamis (`LevelStruktur` & `DivisiStruktur`)
> **Prompt:** "Upgrade modul Struktur Pengurus agar Level Hierarki (Level 1, 2, 3, dst.) dan Divisi Struktur bisa di-CRUD dari Admin, serta setiap pengurus bisa dihubungkan ke atasannya (`parent`) untuk membentuk bagan pohon otomatis."

**Hasil AI Agent:**
- Menambahkan migrasi `0006` dan `0007`, model `LevelStruktur` & `DivisiStruktur`, endpoint CRUD level/divisi, serta `admin_update_bagan_hierarchy` di `core/views.py`.

### Prompt 34: Sinkronisasi Struktur Publik dengan Filter Periode & Detail Divisi
> **Prompt:** "Perbarui halaman publik `/struktur/` agar merender bagan pohon sesuai `LevelStruktur` dan `parent`, mendukung pergantian periode arsip, dan menampilkan halaman detail per divisi."

**Hasil AI Agent:**
- Memperbarui `struktur_view`, `struktur_divisi_detail_view`, dan `templates/pages/struktur.html` agar sinkron penuh dengan data dinamis dari Admin.

---

## Fase 5 — Finalisasi Dev, Keamanan, CMS Beranda & Responsivitas Mobile (Prompt 35–40)

### Prompt 35: Hapus Semua Fitur Download LPJ
> **Prompt:** "Hapus semua fitur download LPJ dari seluruh aplikasi baik di halaman publik, admin header, maupun buku kas."

**Hasil AI Agent:**
- Menghapus `download_lpj_view` di `core/views.py`, menghapus rute `laporan/lpj-keuangan/` di `config/urls.py`, serta menghapus tombol/fungsi `downloadLPJSimulate()` dari `header.html`, `admin/pages/anggaran.html`, `pages/anggaran.html`, dan `beranda.html`.

### Prompt 36: Hapus Fitur Coba Login (Demo) untuk Final Dev
> **Prompt:** "Hapus fitur coba login / simulasi role demo di halaman login karena aplikasi sudah masuk tahap final dev."

**Hasil AI Agent:**
- Menghapus Quick Role Switcher (`selectRole`), notice demo, alert lupa sandi demo, dan value email/password default di `templates/login.html`.
- Menghapus fallback password `'••••••••••••'` di `login_view` (`core/views.py`) sehingga autentikasi murni memakai kredensial database.

### Prompt 37: Sinkronisasi Profil Admin & Fitur Ganti Password Admin
> **Prompt:** "Perbaiki profil yang ada di admin dashboard karena belum sinkron dengan akun yang login, dan buatkan fitur ganti password admin."

**Hasil AI Agent:**
- Memperbarui `header.html` dan `sidebar.html` agar menampilkan nama & role `request.user` yang sedang aktif login.
- Menambahkan kartu **Profil Akun Admin Aktif** (`admin_update_akun_saya` di `/admin-api/profil/akun/`) dan **Ganti Password Admin** (`admin_ganti_password` di `/admin-api/profil/ganti-password/` dengan verifikasi sandi lama dan `update_session_auth_hash`) di `templates/admin/pages/profil.html` dan `static/js/admin.js`.

### Prompt 38: Lengkapi Fitur CRUD Buku Kas & Anggaran
> **Prompt:** "Buat fitur CRUD lengkap untuk Buku Kas dan Anggaran di Admin Dashboard agar transaksi tidak hanya bisa ditambah dan dihapus, tetapi juga dicari, difilter, dan diedit."

**Hasil AI Agent:**
- Menambahkan endpoint `admin_edit_transaksi` (`/admin-api/kas/edit/<int:pk>/`) di `core/views.py` dan `config/urls.py`.
- Menambahkan bar pencarian & filter jenis transaksi, modal Edit Transaksi (`openEditTransactionModal`, `handleEditTransactionSubmit`), serta tombol Edit pada setiap baris/kartu kas di `templates/admin/pages/anggaran.html` dan `static/js/admin.js`.

### Prompt 39: CMS Banner Gambar & Teks Halaman Beranda di Admin
> **Prompt:** "Buat semua banner gambar dan text yang ada di home pages bisa diubah langsung dari halaman admin."

**Hasil AI Agent:**
- Menambahkan 14 field konten beranda (`hero_badge`, `hero_judul`, `hero_deskripsi`, `hero_banner`, `hero_banner_url`, `hero_banner_badge`, `hero_banner_judul`, `hero_banner_deskripsi`, `agenda_badge`, `agenda_judul`, `agenda_deskripsi`, `kas_banner_badge`, `kas_banner_judul`, `kas_banner_deskripsi`) dan `get_hero_banner()` di `core/models.py` serta migrasi `core.0008`.
- Menambahkan form **Banner Gambar & Teks Halaman Beranda** di `templates/admin/pages/profil.html`, menyambungkannya ke `admin_update_profil`, dan menghubungkan `templates/pages/beranda.html` ke field dinamis tersebut serta 3 program kerja terkini dari database.

### Prompt 40: Audit & Perbaikan Layout Mobile-Friendly di Seluruh Halaman + Dokumentasi
> **Prompt:** "Perbaiki layout program kerja, berita dan pengumuman, data mahasiswa pajak, buku kas dan anggaran, serta seluruh halaman user pages supaya ramah di layar HP, lalu buatkan file `PRD.MD`, `desain.MD`, dan `PROMPTS.MD`."

**Hasil AI Agent:**
- Menerapkan pola dual-view (`md:hidden` kartu mobile + `hidden md:block overflow-x-auto` tabel desktop) pada `admin/pages/proker.html`, `admin/pages/anggota.html`, `admin/pages/anggaran.html`, `pages/anggota.html`, dan `pages/anggaran.html`, serta merapikan layout mobile di `admin/pages/berita.html`, `pages/proker.html`, dan `pages/berita.html`.
- Menambahkan `overflow-x-hidden` di `base.html`, `min-w-0` / `truncate` di `navbar.html`, dan memperbaiki overflow elemen mengambang/grid/dropdown di `beranda.html`, `struktur.html`, `arsip.html`, `profil.html`, `kontak.html`, `aspirasi.html`, dan `galeri.html`.
- Menjalankan `python manage.py check` (`System check identified no issues (0 silenced).`) serta menyusun dokumentasi `PRD.MD`, `desain.MD`, dan `PROMPTS.MD`.
### Prompt 41: super seo
> **Prompt:** " buat supaya super seo walaupun saya pake nya vercel gratisan"

**Hasil AI Agent:**
  ⎿  ✓ Add dynamic robots.txt and sitemap.xml
     ✓ Upgrade base.html meta tags and JSON-LD
     ✓ Fix page-specific SEO and noindex tags
     ✓ Optimize Vercel free tier caching and GZip
     ● Add SEO tests and verify

