# pets/models.py
from django.db import models
from django.contrib.auth.models import User


class Pet(models.Model):
    SPECIES_CHOICES = [
        ('cat', 'Cat'),
        ('dog', 'Dog'),
        ('bird', 'Bird'),
        ('other', 'Other'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pets')
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=SPECIES_CHOICES, default='other')
    breed = models.CharField(max_length=100, blank=True)
<<<<<<< HEAD
    gender = models.CharField(max_length=10, blank=True)
=======
    gender = models.CharField(max_length=10, blank=True)  # you can later add choices
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
    date_of_birth = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.owner.username})"
