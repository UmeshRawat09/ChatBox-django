from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

# Create your models here.

class CustomUserManager(BaseUserManager):
    def create_user(self, email, username, first_name, last_name, password=None):
        if not email:
            raise ValueError("Email is required")
        if not username:
            raise ValueError("Username is required")
        if not first_name:
            raise ValueError("Name is required")
        if not password:
            raise ValueError("Password is required")
        
        email = self.normalize_email(email)

        user = self.model(
            email = email,
            username = username,
            first_name = first_name,
            last_name = last_name,
        )

        user.set_password(password)
        user.save(using = self._db)
        return user

    def create_superuser(self, email, username, first_name, last_name, password=None):
        user = self.create_user(
            email = email,
            username = username,
            first_name = first_name,
            last_name = last_name,
            password = password,
        )
        
        user.is_staff = True
        user.is_superuser = True
        user.save(using = self._db)
        return user

class CustomUser(AbstractUser):
    email = models.EmailField('email address', unique=True)
    username = models.CharField(max_length=50, unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS =['username', 'first_name', 'last_name']

    objects = CustomUserManager()

    def __str__(self):
        return self.username
    
