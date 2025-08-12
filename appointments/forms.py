from django import forms
from .models import TimeSlot

class AppointmentForm(forms.Form):
    date = forms.DateField(widget=forms.SelectDateWidget)
    time_slot = forms.ModelChoiceField(queryset=TimeSlot.objects.all())
