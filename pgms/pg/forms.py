from django import forms
from .models import Room

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['room_number', 'floor', 'total_beds', 'rent_per_bed']
        widgets = {
            'room_number': forms.TextInput(attrs={'class': 'w-full border p-2 rounded'}),
            'floor': forms.NumberInput(attrs={'class': 'w-full border p-2 rounded'}),
            'total_beds': forms.NumberInput(attrs={'class': 'w-full border p-2 rounded'}),
            'rent_per_bed': forms.NumberInput(attrs={'class': 'w-full border p-2 rounded'}),
        }
