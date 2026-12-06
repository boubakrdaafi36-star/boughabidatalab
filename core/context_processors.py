from datetime import date

from . import site_config


def site(request):
    return {
        "site": {
            "brand": site_config.BRAND_NAME,
            "owner": site_config.OWNER_NAME,
            "owner_title": site_config.OWNER_TITLE,
            "tagline": site_config.TAGLINE,
            "email": site_config.CONTACT_EMAIL,
            "whatsapp": site_config.WHATSAPP_NUMBER,
            "whatsapp_display": site_config.WHATSAPP_DISPLAY,
            "linkedin": site_config.LINKEDIN_URL,
            "city": site_config.CITY,
            "year": date.today().year,
        }
    }
