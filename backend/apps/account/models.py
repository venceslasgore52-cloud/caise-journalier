from django.db import models
import uuid
import datetime

# create user roles

class UserRole(models.Model):
    ADMIN = 'admin'
    USER = 'client'
    CAISSIER = 'caissier'
    COMTABLE = 'comptable'
    DIRECTEUR = 'directeur'

# base model for user roles
class User(models.Model):
    id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    role=models.ForeignKey(UserRole, on_delete=models.CASCADE)
    email=models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

class Profile(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number=models.CharField(max_length=20)
    address=models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.name
    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'

class SocialAccount(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    provider=models.CharField(max_length=50, choices=[('facebook', 'Facebook'), ('google', 'Google'), ('twitter', 'Twitter')])
    provider_account_id=models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.name
    class Meta:
        verbose_name = 'Social Account'
        verbose_name_plural = 'Social Accounts'