# accounts/views.py
from rest_framework import generics, permissions
<<<<<<< HEAD
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
=======
from .serializers import RegisterSerializer
from django.contrib.auth.models import User
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
