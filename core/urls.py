"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView, TemplateView
from health_check.views import HealthCheckView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path(
        'login/',
        RedirectView.as_view(pattern_name='account_login', permanent=False),
        name='login',
    ),
    path(
        'register/',
        RedirectView.as_view(pattern_name='account_signup', permanent=False),
        name='register',
    ),
    path(
        'logout/',
        RedirectView.as_view(pattern_name='account_logout', permanent=False),
        name='logout',
    ),
    path('accounts/', include('allauth.urls')),
    path('admin/', admin.site.urls),
    path(
        'health/',
        HealthCheckView.as_view(checks=('health_check.checks.Database',)),
        name='health_check_home',
    ),
]

if settings.DEBUG:
    urlpatterns += [
        path('__debug__/', include('debug_toolbar.urls')),
    ]
