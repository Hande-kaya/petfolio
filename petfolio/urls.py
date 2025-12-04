# petfolio/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/pets/', include('pets.urls')),
    path('api/clinics/', include('clinics.urls')),  # will use soon
]
