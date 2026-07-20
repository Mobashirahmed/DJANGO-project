from django import forms
from .models import thought

class ThoughtForm(forms.ModelForm):
    class Meta:
        model = thought
        fields = ['text']