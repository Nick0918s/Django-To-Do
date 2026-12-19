from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "What needs to be done?",
                    "class": "input-field",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "placeholder": "Optional details...",
                    "rows": 2,
                    "class": "input-field",
                }
            ),
        }