# clinics/urls.py
from django.urls import path
from .views import (
    appointments_view,
    find_pet_shops_view,
    book_appointment_view,
    cancel_appointment_view,
    complete_appointment_view,
    appointment_detail_view,
    search_clinics_ajax,
)

urlpatterns = [
    # Appointment pages
    path('appointments/', appointments_view, name='appointments'),
    path('appointments/book/', book_appointment_view, name='book_appointment'),
    path('appointments/<int:appointment_id>/cancel/', cancel_appointment_view, name='cancel_appointment'),
    path('appointments/<int:appointment_id>/complete/', complete_appointment_view, name='complete_appointment'),
    path('appointments/<int:appointment_id>/', appointment_detail_view, name='appointment_detail'),

    # Find Pet Shops - Standalone page
    path('find-pet-shops/', find_pet_shops_view, name='find_pet_shops'),

    # AJAX endpoint
    path('api/search-clinics/', search_clinics_ajax, name='search_clinics'),
]