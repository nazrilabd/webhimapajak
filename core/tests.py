import os
import xml.etree.ElementTree as ET
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from .models import Berita, DivisiStruktur, FormulirOnline, OrganizationProfile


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
