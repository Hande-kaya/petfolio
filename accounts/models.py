# accounts/models.py
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Subscription(models.Model):
    """User subscription tiers"""
    TIER_CHOICES = [
        ('free', 'Free'),
        ('plus', 'Plus'),
        ('premium', 'Premium'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='subscription')
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='free')
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    auto_renew = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.get_tier_display()}"

    @property
    def tier_icon(self):
        """Return emoji icon for tier"""
        icons = {
            'free': '🆓',
            'plus': '⭐',
            'premium': '💎'
        }
        return icons.get(self.tier, '🆓')

    @property
    def tier_color(self):
        """Return color for tier badge"""
        colors = {
            'free': '#6b7280',
            'plus': '#f59e0b',
            'premium': '#8b5cf6'
        }
        return colors.get(self.tier, '#6b7280')

    def can_book_appointments(self):
        """Check if user can book appointments"""
        return self.tier in ['plus', 'premium']

    def can_find_vets(self):
        """Check if user can use find vet feature"""
        return self.tier in ['plus', 'premium']

    def can_access_health_records(self):
        """Check if user can access health records"""
        return self.tier == 'premium'


@receiver(post_save, sender=User)
def create_user_subscription(sender, instance, created, **kwargs):
    """Automatically create a free subscription when user is created"""
    if created:
        Subscription.objects.create(user=instance, tier='free')


@receiver(post_save, sender=User)
def save_user_subscription(sender, instance, **kwargs):
    """Save subscription when user is saved"""
    if hasattr(instance, 'subscription'):
        instance.subscription.save()