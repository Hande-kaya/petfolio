# pets/urls.py
from django.urls import path
from .views import PetListCreateView, PetDetailView

urlpatterns = [
<<<<<<< HEAD
    path('', PetListCreateView.as_view(), name='pet-list-create'),   # /api/pets/
    path('<int:pk>/', PetDetailView.as_view(), name='pet-detail'),   # /api/pets/1/
=======
    path('', PetListCreateView.as_view(), name='pet-list-create'),         # /api/pets/
    path('<int:pk>/', PetDetailView.as_view(), name='pet-detail'),         # /api/pets/1/
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
]
