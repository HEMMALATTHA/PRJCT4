from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import DoctorProfile, PatientProfile

admin.site.register(DoctorProfile)
admin.site.register(PatientProfile)
