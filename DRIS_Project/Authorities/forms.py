# Looi Pei Yi 24071719
from django import forms
from .models import VolunteerAssignment,Shelter
from Citizens.models import UserProfile
from django.contrib.auth.models import User

class VolunteerAssignmentForm(forms.ModelForm):
    class Meta:
        model = VolunteerAssignment
        fields = ['volunteer', 'disaster', 'task_description', 'status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter only users with role 'volunteer'
        volunteer_ids = UserProfile.objects.filter(role='volunteer').values_list('user_id', flat=True)
        self.fields['volunteer'].queryset = User.objects.filter(id__in=volunteer_ids)

class ShelterForm(forms.ModelForm):
    class Meta:
        model = Shelter
        fields = ['name', 'location', 'capacity', 'current_occupancy']

class UserRoleForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['role']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-control'}),
        }