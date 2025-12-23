# petfolio/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # API endpoints
    path('api/auth/', include('accounts.urls')),
    path('api/pets/', include('pets.urls')),
    # Template-based views (no api/ prefix for user-facing pages)
    path('', include('pets.template_urls')),
    path('', include('accounts.subscription_urls')),
    path('', include('clinics.urls')),  # ADD THIS - for /appointments/
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)