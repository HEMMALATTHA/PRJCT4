from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Appointment, TimeSlot
from accounts.models import DoctorProfile, PatientProfile
from django import forms
from datetime import date

class AppointmentForm(forms.Form):
    date = forms.DateField(widget=forms.SelectDateWidget)
    time_slot = forms.ModelChoiceField(queryset=TimeSlot.objects.all())

@login_required
def book_appointment(request, doctor_id):
    doctor = DoctorProfile.objects.get(id=doctor_id)
    patient = PatientProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            dt = form.cleaned_data['date']
            ts = form.cleaned_data['time_slot']
            # Check conflict
            if Appointment.objects.filter(doctor=doctor, date=dt, time_slot=ts).exists():
                form.add_error(None, "This time slot is already booked.")
            else:
                Appointment.objects.create(doctor=doctor, patient=patient, date=dt, time_slot=ts)
                return redirect('appointment_success')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/book_appointment.html', {'form': form, 'doctor': doctor})
