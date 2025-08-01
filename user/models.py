from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # qo‘shimcha maydonlar bo‘lsa bu yerda qo‘shiladi
    is_admin = models.BooleanField(default=False)  # Misol uchun
