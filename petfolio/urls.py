# petfolio/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    # API endpoints
    path('', include('accounts.urls')),
    path('api/pets/', include('pets.urls')),
    # Template-based views (no api/ prefix for user-facing pages)
    path('', include('pets.template_urls')),
    path('', include('accounts.subscription_urls')),
    path('', include('clinics.urls')),  # ADD THIS - for /appointments/
    #public pages
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('about/', TemplateView.as_view(template_name='about_us.html'), name='about_us'),
    path('articles/', TemplateView.as_view(template_name='articles.html'), name='articles'),
    #Article Pages
    path('articles/mental-health/', TemplateView.as_view(template_name='article_mental_health.html'), name='article_mental_health'),
    path('articles/cats-vs-dogs/', TemplateView.as_view(template_name='article_cats_vs_dogs.html'), name='article_cats_vs_dogs'),
    path('articles/regular-checkups/', TemplateView.as_view(template_name='article_checkups.html'), name='article_checkups'),
    path('articles/heart-health/', TemplateView.as_view(template_name='article_heart_health.html'), name='article_heart_health'),
    path('articles/playing-with-pet/', TemplateView.as_view(template_name='article_playing.html'), name='article_playing'),
    path('articles/vaccinations/', TemplateView.as_view(template_name='article_vaccinations.html'), name='article_vaccinations'),
    path('articles/pet-food/', TemplateView.as_view(template_name='article_pet_food.html'), name='article_pet_food'),
    path('articles/cat-litter/', TemplateView.as_view(template_name='article_cat_litter.html'), name='article_cat_litter'),
    path('articles/neutering/', TemplateView.as_view(template_name='article_neutering.html'), name='article_neutering'),
    path('articles/shedding-cycle/', TemplateView.as_view(template_name='article_shedding.html'), name='article_shedding'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

