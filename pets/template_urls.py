# pets/template_urls.py
from django.urls import path
from .template_views import (
    register_view,
    login_view,
    logout_view,
    profile_view,
    add_pet_view,
    edit_pet_view,
    delete_pet_view
)

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('pet/add/', add_pet_view, name='add_pet'),
    path('pet/<int:pet_id>/edit/', edit_pet_view, name='edit_pet'),
    path('pet/<int:pet_id>/delete/', delete_pet_view, name='delete_pet'),
]