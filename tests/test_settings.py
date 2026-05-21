import importlib
import sys

import pytest
from django.core.exceptions import ImproperlyConfigured
from django.test import override_settings

from core.context_processors import social_login_status


PRODUCTION_SETTINGS_MODULES = [
    'core.settings.production',
    'core.settings.base',
]


def import_production_settings(monkeypatch, *, secret_key, allowed_hosts):
    if secret_key is None:
        monkeypatch.delenv('SECRET_KEY', raising=False)
    else:
        monkeypatch.setenv('SECRET_KEY', secret_key)

    if allowed_hosts is None:
        monkeypatch.delenv('ALLOWED_HOSTS', raising=False)
    else:
        monkeypatch.setenv('ALLOWED_HOSTS', allowed_hosts)

    for module_name in PRODUCTION_SETTINGS_MODULES:
        sys.modules.pop(module_name, None)

    return importlib.import_module('core.settings.production')


def test_production_settings_reject_default_secret_key(monkeypatch):
    with pytest.raises(ImproperlyConfigured, match='SECRET_KEY must be set'):
        import_production_settings(
            monkeypatch,
            secret_key=None,
            allowed_hosts='example.com',
        )


def test_production_settings_reject_default_allowed_hosts(monkeypatch):
    with pytest.raises(
        ImproperlyConfigured, match='ALLOWED_HOSTS must be set'
    ):
        import_production_settings(
            monkeypatch,
            secret_key='not-a-real-production-secret',
            allowed_hosts=None,
        )


def test_production_settings_load_with_explicit_secret_and_hosts(monkeypatch):
    production_settings = import_production_settings(
        monkeypatch,
        secret_key='not-a-real-production-secret',
        allowed_hosts='example.com',
    )

    assert production_settings.DEBUG is False
    assert production_settings.SECURE_SSL_REDIRECT is True


@override_settings(SOCIALACCOUNT_PROVIDERS={})
def test_social_login_status_disables_missing_oauth_providers():
    assert social_login_status(None) == {
        'google_oauth_enabled': False,
        'microsoft_oauth_enabled': False,
    }


@override_settings(
    SOCIALACCOUNT_PROVIDERS={
        'google': {},
        'microsoft': {},
    }
)
def test_social_login_status_enables_configured_oauth_providers():
    assert social_login_status(None) == {
        'google_oauth_enabled': True,
        'microsoft_oauth_enabled': True,
    }
