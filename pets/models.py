# pets/models.py
from django.db import models
from django.contrib.auth.models import User
from datetime import date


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
    gender = models.CharField(max_length=10, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    photo = models.ImageField(upload_to='pet_photos/', blank=True, null=True)  # NEW: Photo field
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.owner.username})"

    @property
    def age(self):
        """Calculate pet's age in years"""
        if self.date_of_birth:
            today = date.today()
            age = today.year - self.date_of_birth.year
            # Adjust if birthday hasn't occurred yet this year
            if today.month < self.date_of_birth.month or \
                    (today.month == self.date_of_birth.month and today.day < self.date_of_birth.day):
                age -= 1
            return age
        return None

    @property
    def photo_url(self):
        """Return photo URL or placeholder based on species"""
        if self.photo:
            return self.photo.url
        # Return emoji as fallback (we'll handle this in template)
        return None