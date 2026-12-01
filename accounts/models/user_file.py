from django.conf import settings
from django.db import models


class UserFile(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='files'
    )

    file_url = models.URLField(max_length=500)

    public_id = models.CharField(max_length=255)

    original_name = models.CharField(max_length=255)

    resource_type = models.CharField(max_length=20)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_name

    