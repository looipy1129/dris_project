# Looi Pei Yi 24071719
from django import forms
from .models import VolunteerProfile

class VolunteerProfileForm(forms.ModelForm):
    class Meta:
        model = VolunteerProfile
        fields = ['skills', 'availability']