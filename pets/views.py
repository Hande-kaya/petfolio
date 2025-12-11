# pets/views.py
from rest_framework import generics, permissions
from .models import Pet
from .serializers import PetSerializer


class PetListCreateView(generics.ListCreateAPIView):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only return pets belonging to the current user
        return Pet.objects.filter(owner=self.request.user).order_by('-created_at')


class PetDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only allow users to access their own pets
        return Pet.objects.filter(owner=self.request.user)