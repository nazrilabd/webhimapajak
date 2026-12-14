import os
from xml.sax.saxutils import escape

from django.conf import settings
from django.http import FileResponse, HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.utils import timezone

from .models import Berita, DivisiStruktur, FormulirOnline, OrganizationProfile


def get_site_base_url(request):
    """Kembalikan base URL kanonik (https untuk custom domain atau host aktif)."""
    custom_domain = os.environ.get('CUSTOM_DOMAIN', '').strip()
    if custom_domain:
        domain = custom_domain.replace('https://', '').replace('http://', '').rstrip('/')
        return f"https://{domain}"
    scheme = 'https' if request.is_secure() else request.scheme
    return f"{scheme}://{request.get_host()}"


def robots_txt_view(request):
    """Generate robots.txt dinamis agar mesin pencari mengindeks halaman publik saja."""
    base_url = get_site_base_url(request)
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin-dashboard/",
        "Disallow: /admin-api/",
        "Disallow: /django-admin/",
        "Disallow: /login/",
        "Disallow: /login.html",
        "Disallow: /admin.html",
        "Disallow: /logout/",
        "Disallow: /api/",
        "",
        f"Sitemap: {base_url}/sitemap.xml",
    ]
    response = HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")
    response["Cache-Control"] = "public, max-age=3600, s-maxage=86400, stale-while-revalidate=86400"
    return response


def sitemap_xml_view(request):
    """Generate sitemap.xml dinamis untuk seluruh halaman publik, berita, formulir, dan divisi."""
    base_url = get_site_base_url(request)
    today_iso = timezone.localdate().isoformat()

    static_routes = [
        ('home', 'daily', '1.0'),
        ('berita', 'daily', '0.9'),
        ('profil', 'monthly', '0.8'),
        ('struktur', 'monthly', '0.8'),
        ('proker', 'weekly', '0.8'),
        ('anggaran', 'weekly', '0.8'),
        ('formulir', 'weekly', '0.8'),
        ('galeri', 'weekly', '0.7'),
        ('aspirasi', 'weekly', '0.7'),
        ('kontak', 'monthly', '0.7'),
        ('kritik_saran_semua', 'weekly', '0.6'),
        ('anggota', 'monthly', '0.6'),
        ('arsip', 'monthly', '0.6'),
    ]

    url_entries = []
    for route_name, changefreq, priority in static_routes:
        loc = f"{base_url}{reverse(route_name)}"
        url_entries.append({
            'loc': loc,
            'lastmod': today_iso,
            'changefreq': changefreq,
            'priority': priority,
        })

    for berita in Berita.objects.filter(is_published=True).only('id', 'slug', 'tanggal'):
        if berita.slug:
            path = reverse('berita_detail', kwargs={'slug': berita.slug})
        else:
            path = reverse('berita_detail_by_id', kwargs={'pk': berita.id})
        lastmod = berita.tanggal.isoformat() if berita.tanggal else today_iso
        url_entries.append({
            'loc': f"{base_url}{path}",
            'lastmod': lastmod,
            'changefreq': 'weekly',
            'priority': '0.9',
        })

    for formulir in FormulirOnline.objects.filter(is_active=True).only('id', 'created_at'):
        path = reverse('formulir_detail', kwargs={'pk': formulir.id})
        lastmod = formulir.created_at.date().isoformat() if formulir.created_at else today_iso
        url_entries.append({
            'loc': f"{base_url}{path}",
            'lastmod': lastmod,
            'changefreq': 'weekly',
            'priority': '0.7',
        })

    for divisi in DivisiStruktur.objects.exclude(kode='').only('kode'):
        path = reverse('struktur_divisi_detail', kwargs={'kode': divisi.kode})
        url_entries.append({
            'loc': f"{base_url}{path}",
            'lastmod': today_iso,
            'changefreq': 'monthly',
            'priority': '0.6',
        })

    xml_parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for entry in url_entries:
        xml_parts.append("  <url>")
        xml_parts.append(f"    <loc>{escape(entry['loc'])}</loc>")
        xml_parts.append(f"    <lastmod>{escape(entry['lastmod'])}</lastmod>")
        xml_parts.append(f"    <changefreq>{escape(entry['changefreq'])}</changefreq>")
        xml_parts.append(f"    <priority>{escape(entry['priority'])}</priority>")
        xml_parts.append("  </url>")
    xml_parts.append("</urlset>")

    response = HttpResponse("\n".join(xml_parts), content_type="application/xml; charset=utf-8")
    response["Cache-Control"] = "public, max-age=1800, s-maxage=3600, stale-while-revalidate=7200"
    return response


def favicon_ico_view(request):
    """Serve /favicon.ico untuk crawler mesin pencari (Googlebot) agar ikon situs tidak kosong."""
    profile = OrganizationProfile.objects.first()
    if profile and profile.get_logo():
        logo_url = profile.get_logo()
        if logo_url.startswith(('http://', 'https://', '/')):
            return HttpResponseRedirect(logo_url)

    ico_path = settings.BASE_DIR / 'static' / 'img' / 'favicon.ico'
    if ico_path.exists():
        response = FileResponse(open(ico_path, 'rb'), content_type='image/x-icon')
        response['Cache-Control'] = 'public, max-age=86400, s-maxage=604800'
        return response

    return HttpResponse(status=404)
