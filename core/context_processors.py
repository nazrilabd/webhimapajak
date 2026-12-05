import os

from .models import OrganizationProfile
from .seo import get_site_base_url


def organization_context(request):
    """
    Context processor global agar seluruh template mendapatkan data profile organisasi
    serta metadata SEO (site_url, canonical_url, verifikasi search console).
    """
    profile = OrganizationProfile.objects.first()
    if not profile:
        profile = OrganizationProfile.objects.create()

    site_url = get_site_base_url(request)
    path = '/' if request.path == '/index.html' else request.path
    canonical_url = f"{site_url}{path}"

    return {
        'profile': profile,
        'site_url': site_url,
        'canonical_url': canonical_url,
        'google_site_verification': os.environ.get('GOOGLE_SITE_VERIFICATION', '').strip(),
    }
