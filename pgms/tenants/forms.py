from django import forms
from django.contrib.auth.models import User
from .models import Tenant
from pg.models import Bed

class TenantForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()
    phone = forms.CharField()

    bed = forms.ModelChoiceField(
        queryset=Bed.objects.filter(is_occupied=False)
    )
