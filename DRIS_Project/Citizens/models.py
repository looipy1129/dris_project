# Looi Pei Yi 24071719
from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    USER_ROLES = [
        ('citizen', 'Citizen'),
        ('volunteer', 'Volunteer'),
        ('authority', 'Authority'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=USER_ROLES, default='citizen')


    def __str__(self):
        return f"{self.user.username} - {self.role}"

class DisasterReport(models.Model):
    DISASTER_TYPES = [
        ('flood', 'Flood'),
        ('landslide', 'Landslide'),
        ('haze', 'Haze'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    disaster_type = models.CharField(max_length=20, choices=DISASTER_TYPES)
    location = models.CharField(max_length=255)
    gps_coordinates = models.CharField(max_length=100)
    severity = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_disaster_type_display()} - {self.location}"

class AidRequest(models.Model):
    AID_TYPES = [
        ('food', 'Food'),
        ('shelter', 'Shelter'),
        ('rescue', 'Rescue'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    disaster = models.ForeignKey(DisasterReport, on_delete=models.CASCADE)
    aid_type = models.CharField(max_length=20, choices=AID_TYPES)
    description = models.TextField()
    date_requested = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"AidRequest by {self.user.username} - {self.aid_type}"