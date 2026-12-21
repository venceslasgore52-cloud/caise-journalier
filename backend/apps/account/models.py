from django.db import models
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
import uuid


class UserRole(models.Model):
    ADMIN = 'admin'
    USER = 'client'
    CAISSIER = 'caissier'
    COMTABLE = 'comptable'
    DIRECTEUR = 'directeur'


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The email field is required')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    role=models.ForeignKey(UserRole, on_delete=models.SET_NULL, null=True, blank=True)
    email=models.EmailField(unique=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'last_name']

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