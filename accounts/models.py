from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify
from django.core.validators import RegexValidator


class User(AbstractUser):
    email = models.EmailField(unique=True)
    is_admin = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    terms_and_conditions = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']  # Newest users first
        indexes = [
            models.Index(fields=['email']),  # Faster email lookups
            models.Index(fields=['created_at']),  # Optimize date-based queries
            models.Index(fields=['is_active']),  # Improve active/inactive filtering
        ]
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.user_type})"

    @property
    def user_type(self):
        """Returns user role as readable string"""
        if self.is_superuser:
            return "Superuser"
        return "Admin" if self.is_admin else "User"

    def get_short_name(self):
        """Returns compact name representation"""
        return self.username.split('@')[0]  # Or use first name if available

    def is_terms_accepted(self):
        """Check if user accepted terms (alias for boolean field)"""
        return self.terms_and_conditions



class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True)
    avatar = models.FileField(upload_to='avatars/%Y/%m/%d/', blank=True, null=True)
    phone_number = models.CharField( max_length=15, blank=True, null=True, validators=[RegexValidator(regex=r'^\+?1?\d{9,15}$', message='Enter a valid phone number.')] )
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user}"

    class Meta:
        indexes = [models.Index(fields=['user', 'is_public'])]


