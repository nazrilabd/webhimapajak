# Product Requirements Document (PRD)
## Sistem Informasi Terpadu & Portal Resmi HIMA Perpajakan UIMANDIRI

| Atribut Dokumen | Detail |
|---|---|
| **Nama Produk** | Portal Resmi & Admin Control Panel HIMA Perpajakan UIMANDIRI |
| **Versi Dokumen** | 2.0 (Final Development Release) |
| **Institusi** | Himpunan Mahasiswa Program Studi Perpajakan — Universitas Insan Mandiri (UIMANDIRI) |
| **Status** | Production-Ready |
| **Stack Teknologi** | Django 5.2.8, Neon PostgreSQL, Cloudinary, Tailwind CSS, Chart.js, WhiteNoise, Gunicorn |

---

## 1. Latar Belakang & Visi Produk

### 1.1 Pernyataan Masalah
Pengelolaan organisasi kemahasiswaan (Ormawa) di tingkat program studi sering menghadapi beberapa kendala operasional utama:
1. **Kurangnya Transparansi Keuangan**: Mahasiswa sulit memantau pemasukan iuran, dana kemahasiswaan, realisasi belanja kegiatan, dan bukti kuitansi secara real-time.
2. **Data Kemahasiswaan & Kepengurusan Terfragmentasi**: Data mahasiswa aktif, alumni, struktur organisasi antar periode, dan arsip SK kepengurusan tersebar di dokumen terpisah.
3. **Proses Pendaftaran & Aspirasi Manual**: Pengumpulan pendaftaran event/brevet/relawan pajak serta kotak kritik-saran masih mengandalkan tautan eksternal yang tidak terintegrasi dengan statistik internal organisasi.
4. **Keterbatasan Pengelolaan Konten Publik**: Pengurus kesulitan memperbarui banner halaman utama, berita regulasi fiskal, program kerja, dan galeri dokumentasi tanpa bantuan developer.
5. **Pengalaman Mobile yang Kurang Optimal**: Banyak tabel data dan bagan organisasi sulit dibaca pada layar ponsel mahasiswa.

### 1.2 Visi & Solusi Produk
Membangun satu platform web terintegrasi berbasis **Django + Neon PostgreSQL + Cloudinary** yang menyatukan **Portal Publik Transparan** dan **Admin Control Panel** dalam satu sistem yang aman, responsif di perangkat mobile (`>= 360px`), memiliki jejak audit (*audit trail*), serta memungkinkan seluruh konten publik dikelola secara mandiri oleh pengurus.

---

## 2. Arsitektur Sistem & Tech Stack

### 2.1 Teknologi Backend & Infrastruktur
- **Framework**: Django `5.2.8` (`config/settings.py`, `config/urls.py`, `core/`)
- **Database**: PostgreSQL (Neon PostgreSQL melalui `psycopg2-binary==2.9.11` dan `dj-database-url==3.0.1`)
- **Media & Object Storage**: Cloudinary (`cloudinary==1.47.0`, `django-cloudinary-storage==0.3.0`, `pillow==11.0.0`) untuk penyimpanan foto pengurus, logo organisasi, banner beranda, gambar berita, dokumentasi galeri, bukti kuitansi kas, dan file unggahan responden formulir.
- **Static Files & WSGI Server**: `whitenoise==6.11.0`, `gunicorn==23.0.0`, konfigurasi deployment `Procfile`, `runtime.txt`, `vercel.json`, `build_files.sh`.
- **Environment Management**: `python-dotenv==1.0.1`.

### 2.2 Teknologi Frontend
- **Template Engine**: Django Templates (`templates/base.html`, `templates/pages/`, `templates/admin/`)
- **Styling**: Tailwind CSS (CDN dengan custom theme `brand.navy`, `brand.navyLight`, `brand.navyDark`, `brand.yellow`, `brand.yellowHover`, `brand.yellowLight`)
- **Tipografi & Ikon**: Google Fonts `Plus Jakarta Sans` & Font Awesome `6.4.0`
- **Visualisasi Data**: Chart.js (grafik arus kas, alokasi belanja, respon formulir, aspirasi, program kerja, dan demografi angkatan mahasiswa)
- **Interaktivitas**: Vanilla JavaScript (`static/js/main.js` untuk portal publik, `static/js/admin.js` untuk AJAX CRUD Admin Dashboard dengan proteksi CSRF)

---

## 3. Persona & Matriks Hak Akses

| Persona | Deskripsi | Hak Akses Utama |
|---|---|---|
| **Mahasiswa & Publik** | Mahasiswa Prodi Perpajakan, alumni, dosen, mitra DJP/Tax Center, dan masyarakat umum. | Membaca seluruh halaman portal publik, memfilter data mahasiswa/kas/arsip, mengisi formulir online dinamis, mengirim aspirasi anonim, cek sertifikat, presensi digital, dan mengirim pesan kontak. |
| **Staff Pengurus** (`is_staff=True`, `is_superuser=False`) | Pengurus divisi (Diklat, Kajian, Humas, Media Kreatif) yang diberi akses pengelola. | Login ke `/admin-dashboard/`, mengelola modul operasional (kas, proker, berita, galeri, mahasiswa, formulir, aspirasi), memperbarui profil akun pribadi & mengganti password sendiri. |
| **Super Admin** (`is_staff=True`, `is_superuser=True`) | Ketua Umum, Bendahara Umum, Sekretaris Umum, dan Administrator Sistem. | Seluruh hak Staff Pengurus ditambah pengelolaan identitas organisasi (`OrganizationProfile`), banner & teks halaman beranda, manajemen akun pengelola (`multi_admin`), dan pemantauan penuh `AuditLog`. |

---

## 4. Kebutuhan Fungsional — Portal Publik

### 4.1 Beranda (`/`, `/index.html`)
- **Hero Section Dinamis**: Menampilkan `hero_badge`, `hero_judul`, `hero_deskripsi`, 3 tombol aksi cepat (`Transparansi Kas & Anggaran`, `Pendaftaran Relawan & Anggota`, `Arsip Periode`), serta kartu banner utama (`get_hero_banner`, `hero_banner_badge`, `hero_banner_judul`, `hero_banner_deskripsi`) dan kartu saldo kas berjalan (`saldo_kas`).
- **Statistik Counter Real-Time**: Menampilkan jumlah `total_mahasiswa_aktif`, `total_alumni`, `total_mahasiswa`, dan indikator `100% Transparansi Dana` yang dapat diklik langsung menuju direktori terkait.
- **Sambutan Ketua Umum**: Menampilkan `foto_ketua`, `nama_ketua`, `periode_aktif`, `tagline`, dan `sambutan_ketua` dari `OrganizationProfile`.
- **Agenda Kegiatan & Pelatihan Perpajakan**: Menampilkan 3 program kerja terbaru dari `ProgramKerja` (`proker_list|slice:":3"`) lengkap dengan banner, divisi, status, jadwal, dan lokasi, dengan judul/badge section yang dapat diubah dari admin.
- **Sorotan Transparansi Anggaran**: Menampilkan ringkasan `total_masuk`, `total_keluar`, dan `saldo_kas` secara real-time dengan teks pengantar yang dapat diedit dari admin.
- **Berita & Informasi Terbaru**: Menampilkan 3 artikel berita terpublikasi terbaru (`Berita`).

### 4.2 Tentang Organisasi
- **Profil & Visi Misi (`/profil/`)**: Menampilkan sejarah organisasi, timeline milestone (`2018`, `2020`, `2023`, `2026`), visi, misi, dan makna lambang dari `OrganizationProfile`.
- **Struktur Kepengurusan (`/struktur/` & `/struktur/divisi/<kode>/`)**:
  - Pilihan periode kepengurusan (`?periode=<id>`).
  - Dua mode tampilan: **Bagan Pohon (Org Chart)** dengan fitur zoom (`+`, `-`, `Reset 100%`) dan **Daftar Kartu Pengurus**.
  - Hierarki dinamis berdasarkan `LevelStruktur` dan `DivisiStruktur`, serta halaman detail per divisi (`/struktur/divisi/<kode>/`).
  - Modal detail biodata dan tugas pengurus saat kartu diklik.
- **Data Mahasiswa Seluruh Pajak (`/mahasiswa/`, `/anggota/`)**:
  - Counter total mahasiswa terdata, mahasiswa aktif, dan alumni.
  - Pencarian real-time berdasarkan nama, NIM, angkatan, atau divisi, serta filter status (`Semua`, `Mahasiswa Aktif`, `Alumni Pajak`).
  - Tampilan dual-mode responsif: kartu ringkas di HP (`md:hidden`) dan tabel lengkap di desktop (`hidden md:block`).
  - Modal detail mahasiswa saat tombol `Detail` diklik.
- **Arsip Riwayat Periode (`/arsip/`)**:
  - Pemilih periode kepengurusan (`ArsipPeriode`) dan pencarian nama pengurus.
  - Menampilkan informasi kabinet, masa bakti, SK Rektor, jajaran BPH inti, dan daftar pengurus periode tersebut.

### 4.3 Program Kerja & Transparansi Keuangan
- **Program Kerja (`/proker/`)**: Menampilkan seluruh daftar `ProgramKerja` dengan banner kegiatan, badge divisi, badge status (`Selesai`, `Berjalan`, `Terjadwal`), deskripsi, waktu, lokasi, dan target peserta.
- **Transparansi Kas & Anggaran (`/transparansi-kas/`, `/anggaran/`)**:
  - 4 Kartu Ringkasan: Total Pemasukan (`total_masuk`), Total Pengeluaran (`total_keluar`), Sisa Saldo Kas (`saldo_kas`), dan Status Transparansi Terverifikasi.
  - Visualisasi Chart.js: **Tren Arus Kas Bulanan** (Bar Chart) dan **Alokasi Belanja per Pos Program** (Doughnut/Pie Chart).
  - Daftar Riwayat Transaksi Kas dengan filter (`Semua Transaksi`, `Pemasukan`, `Pengeluaran`), modal pratinjau bukti kuitansi (`viewReceiptModal`), serta tampilan kartu mobile (`md:hidden`) dan tabel desktop (`hidden md:block`).
  - **Catatan**: Fitur unduh/cetak LPJ PDF telah dihapus sepenuhnya sesuai kebijakan final development.

### 4.4 Publikasi, Partisipasi & Layanan
- **Berita & Pengumuman (`/berita/`, `/berita/<slug>/`, `/berita/id/<pk>/`)**: Daftar berita dengan kategori dinamis (`KategoriBerita`) dan halaman detail artikel lengkap beserta tombol bagikan.
- **Galeri Dokumentasi (`/galeri/`)**: Grid foto kegiatan (`GaleriKegiatan`) dengan kategori (`KategoriGaleri`) dan modal pratinjau foto.
- **Formulir Online (`/formulir/`, `/formulir/<pk>/`)**:
  - Daftar formulir aktif (`FormulirOnline`) beserta kuota, deadline, dan jumlah responden.
  - Halaman pengisian khusus per formulir dengan pertanyaan dinamis (teks, paragraf, pilihan ganda, kotak centang, dropdown, upload file) dan endpoint submit `/api/formulir/submit/`.
- **Kotak Aspirasi & Kritik Saran (`/aspirasi/`, `/kritik-saran/`)**:
  - Formulir aspirasi anonim dinamis berdasarkan `AspirasiFormConfig` dan rating kepuasan bintang 1–5 (`/api/aspirasi/submit/`).
  - Halaman publik semua kritik & saran (`/kritik-saran/`) dengan statistik kepuasan, tingkat penanganan, pencarian, filter kategori, dan tampilan tanggapan resmi pengurus.
- **Kontak & Sekretariat (`/kontak/`)**: Informasi alamat, email, WhatsApp, media sosial, dan formulir kirim pesan (`/api/kontak/submit/`).
- **Layanan Verifikasi & Presensi API**: Endpoint `/api/sertifikat/cek/` (`SertifikatDigital`) dan `/api/presensi/submit/` (`PresensiDigital`).

---

## 5. Kebutuhan Fungsional — Admin Control Panel

### 5.1 Autentikasi & Keamanan Akun
- **Halaman Login (`/login/`)**: Autentikasi resmi menggunakan Email atau Username dan Password. Seluruh fitur simulasi role / demo login dan placeholder password telah dihapus.
- **Logout (`/logout/`)**: Mengakhiri sesi dan mencatat aktivitas ke `AuditLog`.
- **Proteksi Akses**: Seluruh route `/admin-dashboard/*` dan `/admin-api/*` dilindungi decorator `@admin_required`.

### 5.2 Modul Manajemen Admin
| Modul | URL Halaman | Endpoint API | Kemampuan Utama |
|---|---|---|---|
| **Dashboard & Statistik** | `/admin-dashboard/` | — | 6 KPI utama, grafik Chart.js (formulir, aspirasi, kas, proker, demografi angkatan). |
| **Buku Kas & Anggaran** | `/admin-dashboard/anggaran/` | `/admin-api/kas/(tambah\|edit\|hapus)/` | **CRUD lengkap** transaksi kas (MASUK/KELUAR), upload/URL kuitansi ke Cloudinary, pencarian & filter jenis, tampilan kartu mobile + tabel desktop. |
| **Formulir & Respon** | `/admin-dashboard/formulir/` | `/admin-api/formulir/*`, `/admin-api/kategori-form/*` | Form builder pertanyaan JSON dinamis, kategori formulir, toggle aktif/tutup, QR Code, analitik responden. |
| **Aspirasi Mahasiswa** | `/admin-dashboard/aspirasi/` | `/admin-api/aspirasi/*` | Konfigurasi pertanyaan form aspirasi, tanggapan admin, ubah status, hapus, analitik rating. |
| **Data Mahasiswa Pajak** | `/admin-dashboard/anggota/` | `/admin-api/anggota/(tambah\|edit\|hapus)/` | CRUD mahasiswa aktif & alumni, tampilan responsif kartu mobile + tabel desktop. |
| **Struktur Pengurus** | `/admin-dashboard/struktur/` | `/admin-api/struktur/*`, `/admin-api/divisi-struktur/*`, `/admin-api/level-struktur/*` | CRUD pengurus, atur parent/level hierarki bagan pohon, CRUD divisi & level struktur. |
| **Arsip Kepengurusan** | `/admin-dashboard/arsip/` | `/admin-api/arsip/(tambah\|edit\|hapus)/` | CRUD periode kabinet, BPH inti, dan penentuan periode aktif. |
| **Program Kerja** | `/admin-dashboard/proker/` | `/admin-api/proker/(tambah\|edit\|hapus)/` | CRUD proker, status pelaksanaan, upload banner kegiatan, kartu mobile + tabel desktop. |
| **Berita & Pengumuman** | `/admin-dashboard/berita/` | `/admin-api/berita/*`, `/admin-api/kategori-berita/*` | CRUD artikel berita, slug otomatis, upload gambar sampul, CRUD kategori berita. |
| **Galeri Dokumentasi** | `/admin-dashboard/galeri/` | `/admin-api/galeri/*`, `/admin-api/kategori-galeri/*` | CRUD foto dokumentasi kegiatan dan CRUD kategori galeri. |
| **Profil, Banner Home & Akun** | `/admin-dashboard/profil/` | `/admin-api/profil/update/`, `/admin-api/profil/akun/`, `/admin-api/profil/ganti-password/` | Sinkronisasi profil akun admin (`request.user`), ganti password admin dengan validasi sandi lama & `update_session_auth_hash`, edit identitas HIMA, logo, foto ketua, serta seluruh banner gambar & teks halaman beranda. |
| **Akun Pengelola** | `/admin-dashboard/pengguna/` | `/admin-api/user/(tambah\|hapus)/` | Tambah & hapus akun pengelola (`Staff Pengurus` / `Super Admin`). |
| **Audit Log** | `/admin-dashboard/audit-log/` | — | Log kronologis seluruh aksi admin beserta nama aktor, aksi, detail, IP address, dan timestamp. |

---

## 6. Model Data Utama (`core/models.py`)
Sistem terdiri dari 21 model Django terrelasi:
1. `OrganizationProfile` (identitas, kontak, logo, foto ketua, serta 14 field banner & teks beranda)
2. `ArsipPeriode`
3. `LevelStruktur`
4. `DivisiStruktur`
5. `PengurusStruktur` (relasi `periode`, `parent`, `level`, `divisi`)
6. `Anggota`
7. `ProgramKerja`
8. `TransaksiKas`
9. `KategoriFormulir`
10. `FormulirOnline`
11. `ResponFormulir`
12. `AspirasiFormConfig`
13. `AspirasiMahasiswa`
14. `KategoriBerita`
15. `Berita`
16. `KategoriGaleri`
17. `GaleriKegiatan`
18. `PesanKontak`
19. `SertifikatDigital`
20. `PresensiDigital`
21. `AuditLog`

---

## 7. Kebutuhan Non-Fungsional & Kriteria Penerimaan
1. **Kompatibilitas Mobile**: Seluruh halaman publik dan admin harus dapat digunakan dengan nyaman pada lebar layar `360px` tanpa *horizontal overflow*.
2. **Keamanan**:
   - Semua permintaan `POST`/`DELETE` AJAX wajib menyertakan `X-CSRFToken`.
   - Tidak ada kredensial default yang terisi otomatis di UI login.
   - Penggantian password wajib memverifikasi kata sandi lama dan menjaga sesi pengguna tetap valid.
3. **Integritas Data & Audit**: Perubahan pada profil organisasi, transaksi kas, berita, struktur, dan akun pengguna wajib tercatat di `AuditLog`.
4. **Kesiapan Produksi**: `python manage.py check` harus bebas error (`0 issues`) dan seluruh migrasi database harus sinkron (`migrate`).
