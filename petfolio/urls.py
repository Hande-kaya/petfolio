# petfolio/urls.py
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    # API endpoints
    path('api/auth/', include('accounts.urls')),
    path('api/pets/', include('pets.urls')),
    path('api/clinics/', include('clinics.urls')),
    # Template-based views
    path('', include('pets.template_urls')),
    # Redirect root to profile/login
    path('', lambda request: redirect('profile' if request.user.is_authenticated else 'login')),
    path('', include('accounts.subscription_urls')),
]