# Looi Pei Yi 24071719
from django.db import models
from django.contrib.auth.models import User
from Volunteers.models import VolunteerProfile
from Citizens.models import DisasterReport,AidRequest
from django.core.exceptions import ValidationError

class VolunteerAssignment(models.Model):
    volunteer = models.ForeignKey(User, on_delete=models.CASCADE)
    disaster = models.ForeignKey(DisasterReport, on_delete=models.CASCADE)
    aid_request = models.ForeignKey(AidRequest, on_delete=models.SET_NULL, null=True, blank=True)
    task_description = models.CharField(max_length=255)
    assigned_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ], default='assigned')

    def __str__(self):
        return f"{self.volunteer.username} assigned to {self.task_description}"

class Shelter(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    capacity = models.IntegerField()
    current_occupancy = models.IntegerField(default=0)

    def clean(self):
        if self.current_occupancy > self.capacity:
            raise ValidationError('Current occupancy cannot exceed total capacity.')

    @property
    def available_space(self):
        return max(0, self.capacity - self.current_occupancy)

    def __str__(self):
        return f"{self.name} - {self.location} (Available: {self.available_space})"