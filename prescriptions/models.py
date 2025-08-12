from django.db import models

# Create your models here.
from django.db import models
from accounts.models import DoctorProfile, PatientProfile

class Prescription(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE)
    date_issued = models.DateField(auto_now_add=True)
    details = models.TextField()

    def __str__(self):
        return f"Prescription for {self.patient} by {self.doctor}"
