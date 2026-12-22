from django.db import models
from django.contrib.auth.hashers import make_password, check_password
import secrets
from application.models import ApplicationModel

# Create your models here.


class APIKey(models.Model):
    service = models.ForeignKey(ApplicationModel, on_delete=models.CASCADE)
    key_name = models.CharField(default="My Log Api")
    created_at = models.DateTimeField(auto_now_add=True)
    prefix = models.CharField(max_length=8, unique=True, db_index=True, editable=False)
    active = models.BooleanField(default=True, editable=False)
    hashed_key = models.CharField(max_length=128, editable=False)

    @classmethod
    def create_key(cls, app: ApplicationModel, name: str):
        secret = secrets.token_urlsafe(32)
        prefix = secrets.token_urlsafe(6)[:8]
        raw_key = f"{prefix}.{secret}"

        return make_password(raw_key), prefix, raw_key

    def is_valid(self, raw_key: str):
        if not self.active and "." not in raw_key:
            return False

        return check_password(raw_key, self.hashed_key)

    def __str__(self):
        return self.key_name
