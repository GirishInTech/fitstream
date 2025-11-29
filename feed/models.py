from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class FitnessRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    data_type = models.CharField(max_length=64)   # e.g., steps, heart_rate
    value = models.FloatField()
    timestamp = models.DateTimeField()            # time recorded on the device
    source = models.CharField(max_length=128, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.data_type}: {self.value} at {self.timestamp}"
