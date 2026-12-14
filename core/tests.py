import os
import xml.etree.ElementTree as ET
from unittest.mock import patch

from io import BytesIO
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
import openpyxl

from .models import Berita, DivisiStruktur, FormulirOnline, OrganizationProfile, ResponFormulir


class SEOTests(TestCase):
    def setUp(self):
        self.profile = OrganizationProfile.objects.create(
            nama_organisasi='HIMA PERPAJAKAN UIMANDIRI',
            tagline='Integritas, Profesionalitas, dan Akuntabilitas',
            deskripsi='Portal resmi mahasiswa perpajakan UIMANDIRI.',
        )
        self.berita_pub = Berita.objects.create(
            judul='Sosialisasi Coretax DJP 2026',
            slug='sosialisasi-coretax-djp-2026',
            kategori='Coretax DJP',
            penulis='Humas HIMA',
            ringkasan='Sosialisasi sistem Coretax terbaru bersama Kanwil DJP.',
            isi='Isi berita lengkap mengenai Coretax DJP.',
            is_published=True,
        )
        self.berita_draft = Berita.objects.create(
            judul='Draft Berita Internal',
            slug='draft-berita-internal',
            kategori='Internal',
            penulis='Humas HIMA',
            ringkasan='Draft yang belum dipublikasikan.',
            isi='Konten draft.',
            is_published=False,
        )
        self.formulir = FormulirOnline.objects.create(
            judul='Pendaftaran Brevet Pajak A/B',
            slug='pendaftaran-brevet-a-b',
            deskripsi='Formulir pendaftaran pelatihan Brevet Pajak.',
            is_active=True,
        )
        self.divisi = DivisiStruktur.objects.create(
            kode='DIKLAT',
            nama='Divisi Diklat & Brevet',
            deskripsi='Menyelenggarakan pelatihan perpajakan.',
        )

    def test_robots_txt(self):
        response = self.client.get(reverse('robots_txt'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('text/plain', response['Content-Type'])
        self.assertIn('Cache-Control', response)
        body = response.content.decode('utf-8')
        self.assertIn('Allow: /', body)
        self.assertIn('Disallow: /admin-dashboard/', body)
        self.assertIn('Disallow: /login/', body)
        self.assertIn('Sitemap:', body)
        self.assertIn('/sitemap.xml', body)

    def test_sitemap_xml(self):
        response = self.client.get(reverse('sitemap_xml'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('application/xml', response['Content-Type'])
        self.assertIn('Cache-Control', response)
        body = response.content.decode('utf-8')
        root = ET.fromstring(body)
        ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        locs = [el.text for el in root.findall('sm:url/sm:loc', ns)]
        self.assertTrue(any(loc.endswith('/') for loc in locs))
        self.assertTrue(any('/berita/sosialisasi-coretax-djp-2026/' in loc for loc in locs))
        self.assertFalse(any('/berita/draft-berita-internal/' in loc for loc in locs))
        self.assertTrue(any(f'/formulir/{self.formulir.id}/' in loc for loc in locs))
        self.assertTrue(any('/struktur/divisi/DIKLAT/' in loc for loc in locs))

    def test_home_seo_meta_and_json_ld(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('<meta name="description"', html)
        self.assertIn('<link rel="canonical"', html)
        self.assertIn('property="og:title"', html)
        self.assertIn('property="og:description"', html)
        self.assertIn('property="og:image"', html)
        self.assertIn('name="twitter:card"', html)
        self.assertIn('application/ld+json', html)
        self.assertIn('"@type": "Organization"', html)
        self.assertIn('"@type": "WebSite"', html)

    def test_index_html_canonical_normalizes_to_root(self):
        response = self.client.get('/index.html', HTTP_HOST='example.vercel.app')
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('<link rel="canonical" href="http://example.vercel.app/">', html)

    def test_berita_detail_seo_and_structured_data(self):
        response = self.client.get(
            reverse('berita_detail', kwargs={'slug': self.berita_pub.slug})
        )
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn(f'<title>{self.berita_pub.judul} -', html)
        self.assertNotIn('Struktur Kepengurusan -', html)
        self.assertIn('property="og:type" content="article"', html)
        self.assertIn('"@type": "NewsArticle"', html)
        self.assertIn('"@type": "BreadcrumbList"', html)

    def test_login_page_has_noindex(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('<meta name="robots" content="noindex, nofollow">', html)

    def test_google_site_verification_env_var(self):
        with patch.dict(os.environ, {'GOOGLE_SITE_VERIFICATION': 'test-gsc-token-123'}):
            response = self.client.get(reverse('home'))
            html = response.content.decode('utf-8')
            self.assertIn(
                '<meta name="google-site-verification" content="test-gsc-token-123">',
                html,
            )

    def test_favicon_ico_and_crawlable_icon_links(self):
        response = self.client.get('/favicon.ico')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'image/x-icon')

        home_resp = self.client.get(reverse('home'))
        html = home_resp.content.decode('utf-8')
        self.assertNotIn('data:image/svg+xml', html)
        self.assertIn('href="/favicon.ico"', html)
        self.assertRegex(html, r'favicon-48x48(\.[a-f0-9]+)?\.png')


class FormulirQuotaTests(TestCase):
    def setUp(self):
        self.profile = OrganizationProfile.objects.create(
            nama_organisasi='HIMA PERPAJAKAN UIMANDIRI',
        )
        self.formulir = FormulirOnline.objects.create(
            judul='Workshop Pajak Terbatas',
            slug='workshop-pajak-terbatas',
            deskripsi='Formulir dengan kuota 2 peserta.',
            kuota=2,
            is_active=True,
        )

    def test_form_open_until_quota_reached(self):
        self.assertFalse(self.formulir.is_kuota_penuh())
        self.assertTrue(self.formulir.is_open())

        # First submission succeeds
        res1 = self.client.post(reverse('api_submit_formulir'), {
            'form_id': self.formulir.id,
            'nama_lengkap': 'Peserta Satu',
            'nim': '24141010001',
            'no_whatsapp': '081234567890',
            'email': 'satu@example.com',
        })
        self.assertEqual(res1.status_code, 200)
        self.assertEqual(res1.json()['status'], 'success')
        self.assertFalse(self.formulir.is_kuota_penuh())

        # Second submission (reaches kuota=2) succeeds
        res2 = self.client.post(reverse('api_submit_formulir'), {
            'form_id': self.formulir.id,
            'nama_lengkap': 'Peserta Dua',
            'nim': '24141010002',
            'no_whatsapp': '081234567891',
            'email': 'dua@example.com',
        })
        self.assertEqual(res2.status_code, 200)
        self.assertEqual(res2.json()['status'], 'success')
        self.assertTrue(self.formulir.is_kuota_penuh())
        self.assertFalse(self.formulir.is_open())

        # Third submission is rejected because quota is full
        res3 = self.client.post(reverse('api_submit_formulir'), {
            'form_id': self.formulir.id,
            'nama_lengkap': 'Peserta Tiga',
            'nim': '24141010003',
            'no_whatsapp': '081234567892',
            'email': 'tiga@example.com',
        })
        self.assertEqual(res3.status_code, 400)
        self.assertEqual(res3.json()['status'], 'error')
        self.assertIn('kuota', res3.json()['message'].lower())
        self.assertEqual(ResponFormulir.objects.filter(formulir=self.formulir).count(), 2)

    def test_formulir_detail_hides_form_when_quota_full(self):
        ResponFormulir.objects.create(
            formulir=self.formulir,
            nama_lengkap='A',
            nim='1',
            no_whatsapp='081',
            email='a@example.com',
        )
        ResponFormulir.objects.create(
            formulir=self.formulir,
            nama_lengkap='B',
            nim='2',
            no_whatsapp='082',
            email='b@example.com',
        )

        detail_res = self.client.get(reverse('formulir_detail', kwargs={'pk': self.formulir.id}))
        self.assertEqual(detail_res.status_code, 200)
        html = detail_res.content.decode('utf-8')
        self.assertNotIn('id="dedicated-gform"', html)
        self.assertIn('Kuota Formulir Sudah Terpenuhi', html)

        list_res = self.client.get(reverse('formulir'))
        self.assertEqual(list_res.status_code, 200)
        list_html = list_res.content.decode('utf-8')
        self.assertIn('Kuota Terpenuhi', list_html)
        self.assertNotIn(f'/formulir/{self.formulir.id}/', list_html)

    def test_inactive_form_submission_rejected(self):
        self.formulir.is_active = False
        self.formulir.save()

        res = self.client.post(reverse('api_submit_formulir'), {
            'form_id': self.formulir.id,
            'nama_lengkap': 'Peserta',
            'nim': '24141010009',
            'no_whatsapp': '081234567899',
            'email': 'p@example.com',
        })
        self.assertEqual(res.status_code, 400)
        self.assertEqual(res.json()['status'], 'error')


class FormulirExcelExportTests(TestCase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(
            username='admin_test',
            email='admin@example.com',
            password='password123',
        )
        self.formulir = FormulirOnline.objects.create(
            judul='Pelatihan Brevet Pajak: Batch 1',
            slug='pelatihan-brevet-pajak-batch-1',
            deskripsi='Formulir uji export excel.',
            kuota=50,
            pertanyaan=[
                {
                    'id': 'q_divisi',
                    'label': 'Pilihan Kelas',
                    'tipe': 'radio',
                    'required': True,
                    'options': ['Reguler', 'Eksekutif'],
                },
                {
                    'id': 'q_skill',
                    'label': 'Keahlian',
                    'tipe': 'checkbox',
                    'required': False,
                    'options': ['Excel', 'SPT'],
                },
            ],
            is_active=True,
        )
        self.respon = ResponFormulir.objects.create(
            formulir=self.formulir,
            nama_lengkap='Siti Rahmawati',
            nim='24141010077',
            prodi_fakultas='Perpajakan / FEB',
            no_whatsapp='081234567890',
            email='siti@example.com',
            catatan='Siap mengikuti pelatihan',
            jawaban={'q_divisi': 'Eksekutif', 'q_skill': ['Excel', 'SPT']},
        )

    def test_export_requires_admin_login(self):
        res = self.client.get(reverse('admin_export_formulir_excel', kwargs={'pk': self.formulir.id}))
        self.assertEqual(res.status_code, 401)

    def test_export_single_formulir_excel(self):
        self.client.force_login(self.admin_user)
        res = self.client.get(reverse('admin_export_formulir_excel', kwargs={'pk': self.formulir.id}))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res['Content-Type'],
            'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        self.assertIn('.xlsx', res['Content-Disposition'])

        wb = openpyxl.load_workbook(BytesIO(res.content))
        ws = wb.active
        headers = [cell.value for cell in ws[1]]
        self.assertIn('Nama Lengkap', headers)
        self.assertIn('Pilihan Kelas', headers)
        self.assertIn('Keahlian', headers)

        row_values = [cell.value for cell in ws[2]]
        self.assertIn('Siti Rahmawati', row_values)
        self.assertIn('24141010077', row_values)
        self.assertIn('Eksekutif', row_values)
        self.assertIn('Excel, SPT', row_values)

    def test_export_all_formulir_excel(self):
        self.client.force_login(self.admin_user)
        res = self.client.get(reverse('admin_export_all_formulir_excel'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res['Content-Type'],
            'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )

        wb = openpyxl.load_workbook(BytesIO(res.content))
        ws = wb.active
        self.assertEqual(ws.title, 'Semua Respon Formulir')
        headers = [cell.value for cell in ws[1]]
        self.assertIn('Formulir', headers)
        self.assertIn('Jawaban Kuesioner', headers)
        row_values = [cell.value for cell in ws[2]]
        self.assertIn('Pelatihan Brevet Pajak: Batch 1', row_values)
        self.assertIn('Siti Rahmawati', row_values)


class FormulirDynamicFieldsAndPagesTests(TestCase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(
            username='admin_gform',
            email='admingform@example.com',
            password='password123',
        )
        self.formulir = FormulirOnline.objects.create(
            judul='Formulir Custom Admin Only',
            slug='formulir-custom-admin-only',
            deskripsi='Hanya pertanyaan dari admin.',
            kuota=20,
            pertanyaan=[
                {
                    'id': 'q_pilihan',
                    'label': 'Pilihan Sesi',
                    'tipe': 'radio',
                    'required': True,
                    'options': ['Pagi', 'Siang'],
                },
                {
                    'id': 'q_dokumen',
                    'label': 'Upload KTM',
                    'tipe': 'file',
                    'required': True,
                    'options': [],
                },
            ],
            is_active=True,
        )

    def test_user_form_does_not_add_hardcoded_fields(self):
        res = self.client.get(reverse('formulir_detail', kwargs={'pk': self.formulir.id}))
        self.assertEqual(res.status_code, 200)
        html = res.content.decode('utf-8')
        form_start = html.index('<form id="dedicated-gform"')
        form_end = html.index('</form>', form_start)
        form_html = html[form_start:form_end]
        self.assertNotIn('name="nama_lengkap"', form_html)
        self.assertNotIn('name="nim"', form_html)
        self.assertNotIn('name="prodi_fakultas"', form_html)
        self.assertNotIn('name="no_whatsapp"', form_html)
        self.assertNotIn('name="berkas"', form_html)
        self.assertNotIn('name="catatan"', form_html)
        self.assertIn("q.tipe === 'file'", html)

    def test_submit_only_admin_questions_with_file_input(self):
        from django.core.files.uploadedfile import SimpleUploadedFile
        uploaded = SimpleUploadedFile('ktm.pdf', b'%PDF-1.4 test content', content_type='application/pdf')
        res = self.client.post(
            reverse('api_submit_formulir'),
            {
                'form_id': self.formulir.id,
                'jawaban_json': '{"q_pilihan": "Pagi"}',
                'q_dokumen': uploaded,
            },
        )
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data['status'], 'success')
        respon = ResponFormulir.objects.get(id=data['respon_id'])
        self.assertEqual(respon.jawaban.get('q_pilihan'), 'Pagi')
        self.assertTrue(respon.jawaban.get('q_dokumen'))

    def test_admin_grafik_and_respon_dedicated_pages(self):
        respon = ResponFormulir.objects.create(
            formulir=self.formulir,
            jawaban={'q_pilihan': 'Siang', 'q_dokumen': '/media/hima/ktm.pdf'},
        )
        # Unauthenticated should redirect to login
        self.assertEqual(
            self.client.get(reverse('admin_formulir_grafik', kwargs={'pk': self.formulir.id})).status_code,
            302,
        )
        self.client.force_login(self.admin_user)
        grafik_res = self.client.get(reverse('admin_formulir_grafik', kwargs={'pk': self.formulir.id}))
        self.assertEqual(grafik_res.status_code, 200)
        self.assertIn('Formulir Custom Admin Only', grafik_res.content.decode('utf-8'))

        respon_res = self.client.get(reverse('admin_formulir_respon', kwargs={'pk': self.formulir.id}))
        self.assertEqual(respon_res.status_code, 200)
        self.assertIn('Siang', respon_res.content.decode('utf-8'))

        detail_res = self.client.get(reverse('admin_respon_detail', kwargs={'pk': respon.id}))
        self.assertEqual(detail_res.status_code, 200)
        self.assertIn('Pilihan Sesi', detail_res.content.decode('utf-8'))
        self.assertIn('Upload KTM', detail_res.content.decode('utf-8'))
