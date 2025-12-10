# pets/views.py
from rest_framework import generics, permissions
from .models import Pet
from .serializers import PetSerializer


class PetListCreateView(generics.ListCreateAPIView):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
<<<<<<< HEAD
        # Only current user's pets
=======
        # only current user's pets
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
        return Pet.objects.filter(owner=self.request.user).order_by('-created_at')


class PetDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
<<<<<<< HEAD
        # Again, lock to current user's pets
=======
        # again, only allow user to access their own pets
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
        return Pet.objects.filter(owner=self.request.user)
