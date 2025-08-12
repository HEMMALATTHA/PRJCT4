from django.db import models

# Create your models here.
from django.db import models
from accounts.models import PatientProfile

class MedicalHistory(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class TestResult(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    file = models.FileField(upload_to='test_results/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
