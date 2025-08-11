from django.db import models
from datetime import datetime

# Create your models here.
class Admin(models.Model):
    admin_name = models.CharField(max_length=100)
    admin_email = models.CharField(max_length=100)
    admin_contact = models.CharField(max_length=100)
    admin_password = models.CharField(max_length=100)
    
class Department(models.Model):
    department_name = models.CharField(max_length=100)


class AppointmentScheduled(models.Model):
    request = models.ForeignKey('Patient.Appoinment_request', on_delete=models.CASCADE)
    doctor = models.ForeignKey('Guest.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('Guest.Patient', on_delete=models.CASCADE)
    date = models.CharField(max_length=100)
    consultation_fee = models.CharField(max_length=100)
    schedule_status = models.CharField(max_length=100, default='Pending')