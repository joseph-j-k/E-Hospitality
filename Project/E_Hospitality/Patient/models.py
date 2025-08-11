from django.db import models
# Create your models here.
class Appoinment_request(models.Model):
    patient = models.ForeignKey('Guest.Patient', on_delete=models.CASCADE)
    datetime = models.CharField(max_length=100)
    department = models.ForeignKey('Admin.Department', on_delete=models.CASCADE)
    reason = models.TextField()
    
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    
    
class Payment(models.Model):
    appointment = models.ForeignKey('Admin.AppointmentScheduled', on_delete=models.CASCADE)
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=20, default='Pending')
    
