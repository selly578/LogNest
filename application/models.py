from django.db import models

# Create your models here.


class ApplicationModel(models.Model):
    ENV_APP = (("PROD", "Production"), ("DEV", "Development"), ("STG", "Staging"))
    name = models.CharField(
        max_length=150, verbose_name="app name", null=False, blank=False
    )
    description = models.TextField(null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_update = models.DateTimeField(auto_now=True)
    url = models.URLField(null=False, blank=True)
    env = models.CharField(choices=ENV_APP, default="DEV")

    def __str__(self):
        return self.name
