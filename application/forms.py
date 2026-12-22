from django.forms import ModelForm, TextInput, Textarea, Select, URLInput
from logger.models import Log
from api.models import APIKey
from .models import ApplicationModel


class appForm(ModelForm):
    class Meta:
        model = ApplicationModel
        fields = ["name", "description", "env", "url"]

        widgets = {
            "name": TextInput(
                attrs={
                    "class": "form-control bg-dark text-light border-secondary",
                    "placeholder": "e.g. Inventory API",
                }
            ),
            "description": Textarea(
                attrs={
                    "class": "form-control bg-dark text-light border-secondary",
                    "rows": 3,
                    "placeholder": "Describe your application...",
                }
            ),
            "env": Select(
                attrs={
                    "class": "form-select bg-dark text-light border-secondary",
                }
            ),
            "url": URLInput(
                attrs={
                    "class": "form-control bg-dark text-light border-secondary",
                    "placeholder": "https://api.example.com",
                }
            ),
        }


class ApiKeyForm(ModelForm):
    class Meta:
        model = APIKey
        fields = ["key_name", "service"]

        widgets = {
            "key_name": TextInput(
                attrs={
                    "class": "form-control bg-dark text-light border-secondary",
                    "placeholder": "e.g. Production Server",
                }
            ),
            "service": Select(
                attrs={
                    "class": "form-select bg-dark text-light border-secondary",
                }
            ),
        }
