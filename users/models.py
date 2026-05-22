from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from io import BytesIO
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw
import random

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен')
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
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=124)
    surname = models.CharField(max_length=124)
    avatar = models.ImageField(upload_to='avatars/')
    phone = models.CharField(max_length=12)
    github_url = models.URLField(blank=True, null=True)
    about = models.CharField(max_length=256, blank=True, null=True)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    
    # ВАРИАНТ 1: Избранные проекты
    favorites = models.ManyToManyField(
        'projects.Project', 
        blank=True, 
        related_name='interested_users'
    )

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'surname', 'phone']

    def save(self, *args, **kwargs):
        if not self.avatar:
            colors = ['#FF5733', '#33FF57', '#3357FF', '#F333FF', '#33FFF3', '#FFC733']
            bg_color = random.choice(colors)
            img = Image.new('RGB', (200, 200), color=bg_color)
            draw = ImageDraw.Draw(img)
            initial = self.name[0].upper() if self.name else 'U'
            draw.text((90, 90), initial, fill=(255, 255, 255))
            buffer = BytesIO()
            img.save(buffer, format='PNG')
            file_name = f'avatar_{self.email}.png'
            self.avatar.save(file_name, ContentFile(buffer.getvalue()), save=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} {self.surname}'