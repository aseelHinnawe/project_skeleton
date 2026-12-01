from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)

    profile_image_url = models.URLField(
        max_length=500,
        blank=True,
        null=True
    )

    profile_image_public_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    