from django.db import models
from uuid import uuid4
from application.models import ApplicationModel

# Create your models here.


class Log(models.Model):
    LEVEL = (
        ("ERR", "Error"),
        ("WARN", "Warning"),
        ("INFO", "Info"),
        ("SUCCESS", "Success"),
        ("DEBUG", "Debug"),
    )

    uuid = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    service = models.ForeignKey(
        ApplicationModel, on_delete=models.CASCADE, related_name="logs"
    )
    name = models.CharField(null=False, blank=False, default="generic log")
    timestamp = models.DateTimeField(auto_now_add=True)
    level = models.CharField(choices=LEVEL, null=False)
    message = models.TextField(null=True, blank=True)
    metadata = models.JSONField(null=True, blank=True)
    _exception = models.CharField(null=True, blank=True)

    @property
    def clean_type(self):
        """Exposes the _type attribute safely to the template engine."""
        return self._type

    @property
    def clean_exc(self):
        return self._exception

    class Meta:
        ordering = ["-timestamp"]
