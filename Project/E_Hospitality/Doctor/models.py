from django.db import models
# Create your models here.
class DoctorSchedule(models.Model):
     doctor = models.ForeignKey('Guest.Doctor', on_delete=models.CASCADE)
     days_of_week=models.CharField(max_length=300)
     starting_time=models.CharField(max_length=100)
     end_time=models.CharField(max_length=100)
     
     
class Prescription(models.Model):
    appointment = models.ForeignKey('Admin.AppointmentScheduled', on_delete=models.CASCADE)
    doctor = models.ForeignKey('Guest.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('Guest.Patient', on_delete=models.CASCADE)
    date = models.DateField()
    notes = models.TextField()

     