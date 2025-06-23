# Looi Pei Yi 24071719
from django import forms
from django.contrib.auth.models import User
from .models import UserProfile,DisasterReport,AidRequest

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput, label='Confirm Password')

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password2 = cleaned_data.get("password2")

        if password and password2 and password != password2:
            self.add_error('password2', "Passwords do not match.")

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['role']

class DisasterReportForm(forms.ModelForm):
    class Meta:
        model = DisasterReport
        fields = ['disaster_type', 'location', 'gps_coordinates', 'severity']
        widgets = {
            'gps_coordinates': forms.TextInput(attrs={'id': 'gps_coordinates'}),
        }

class AidRequestForm(forms.ModelForm):
    class Meta:
        model = AidRequest
        fields = ['disaster', 'aid_type', 'description']