from django.conf import settings


def social_login_status(_request):
    providers = getattr(settings, 'SOCIALACCOUNT_PROVIDERS', {})
    return {
        'google_oauth_enabled': 'google' in providers,
        'microsoft_oauth_enabled': 'microsoft' in providers,
    }
