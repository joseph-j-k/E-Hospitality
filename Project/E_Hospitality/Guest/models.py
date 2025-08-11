from django.db import models
# Create your models here.
class Patient(models.Model):
    patient_first = models.CharField(max_length=100)
    patient_last = models.CharField(max_length=100)
    patient_dob = models.CharField(max_length=100)
    patient_gender = models.CharField(max_length=100)
    patient_email = models.CharField(max_length=100)
    patient_contact = models.CharField(max_length=100)
    patient_address = models.TextField()
    patient_blood_group = models.CharField(max_length=100)
    patient_photo = models.ImageField(null=True, blank=True,  upload_to='images/')
    patient_password = models.CharField(max_length=100)
    patient_status = models.BooleanField(default=False)
    
    
class Doctor(models.Model):
    doctor_first = models.CharField(max_length=100)
    doctor_last = models.CharField(max_length=100)
    doctor_email = models.CharField(max_length=100)
    doctor_password = models.CharField(max_length=100)
    department = models.ForeignKey('Admin.Department', on_delete=models.CASCADE)
    doctor_qualification = models.TextField()
    doctor_experience = models.TextField()

    
    
    
