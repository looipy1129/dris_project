# Looi Pei Yi 24071719
from django.db import models
from django.contrib.auth.models import User

class VolunteerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skills = models.TextField()
    AVAILABILITY_CHOICES = [
        ('weekdays_day', 'Weekdays (9am–5pm)'),
        ('weekends', 'Weekends Only'),
        ('evenings', 'Evenings Only'),
        ('full_time', 'Available Full-Time'),
        ('on_call', 'On-call for Emergencies'),
    ]

    availability = models.CharField(max_length=100, choices=AVAILABILITY_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.availability}"