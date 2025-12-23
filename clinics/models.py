# clinics/models.py
from django.db import models
from django.contrib.auth.models import User
from pets.models import Pet


class Clinic(models.Model):
    """Veterinary clinic or pet shop"""
    CLINIC_TYPE_CHOICES = [
        ('vet', 'Veterinary Clinic'),
        ('petshop', 'Pet Shop'),
        ('both', 'Vet & Pet Shop'),
    ]

    name = models.CharField(max_length=200)
    clinic_type = models.CharField(max_length=20, choices=CLINIC_TYPE_CHOICES, default='vet')
    address = models.TextField()
    phone = models.CharField(max_length=50, blank=True)

    # Turkish location
    il = models.CharField(max_length=100, default='İstanbul')  # Province
    ilce = models.CharField(max_length=100, blank=True)  # District
    mahalle = models.CharField(max_length=100, blank=True)  # Neighborhood

    # Coordinates for map
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['il', 'ilce', 'name']

    def __str__(self):
        return f"{self.name} - {self.ilce}, {self.il}"

    @property
    def full_location(self):
        parts = [self.mahalle, self.ilce, self.il]
        return ', '.join([p for p in parts if p])


class Appointment(models.Model):
    """Appointment model for pet clinic visits"""

    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    PURPOSE_CHOICES = [
        ('checkup', 'Regular Checkup'),
        ('vaccination', 'Vaccination'),
        ('surgery', 'Surgery'),
        ('grooming', 'Grooming'),
        ('dental', 'Dental Care'),
        ('emergency', 'Emergency'),
        ('other', 'Other'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    clinic = models.ForeignKey(Clinic, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments')

    date = models.DateField()
    time = models.TimeField()
    purpose = models.CharField(max_length=50, choices=PURPOSE_CHOICES, default='checkup')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.pet.name} - {self.clinic.name if self.clinic else 'No Clinic'} on {self.date}"

    @property
    def status_icon(self):
        """Return emoji for status"""
        icons = {
            'scheduled': '🟡',
            'completed': '🟢',
            'cancelled': '🔴'
        }
        return icons.get(self.status, '⚪')

    @property
    def status_color(self):
        """Return color for status badge"""
        colors = {
            'scheduled': '#f59e0b',
            'completed': '#10b981',
            'cancelled': '#ef4444'
        }
        return colors.get(self.status, '#6b7280')

    @property
    def is_upcoming(self):
        """Check if appointment is in the future"""
        from datetime import date, datetime
        now = datetime.now()
        appointment_datetime = datetime.combine(self.date, self.time)
        return appointment_datetime > now and self.status == 'scheduled'

    @property
    def map_url(self):
        """Generate OpenStreetMap URL for directions"""
        if self.clinic and self.clinic.latitude and self.clinic.longitude:
            return f"https://www.openstreetmap.org/?mlat={self.clinic.latitude}&mlon={self.clinic.longitude}#map=16/{self.clinic.latitude}/{self.clinic.longitude}"
        return None