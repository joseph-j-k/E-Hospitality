from django.shortcuts import render, redirect, get_object_or_404
from Admin.models import Department, AppointmentScheduled
from Guest.models import Patient
from .models import Appoinment_request
from Doctor.models import Prescription
from .models import Payment

# Create your views here.
def home_page(request):
    return render(request, 'Patient/HomePage.html')


def take_appointment(request):
    patient_id = request.session.get('patient_id')
    depts = Department.objects.all()
    patients = Patient.objects.get(id=patient_id)
    full_name = f"{patients.patient_first} {patients.patient_last}"
     
    if request.method == 'POST':
        appointment_date = request.POST['appointment_date']
        department = request.POST['department']
        reason = request.POST['message']
        
        appointment_request = Appoinment_request.objects.create(
            patient = patients,
            datetime = appointment_date,
            department = Department.objects.get(id=department),
            reason = reason,
        )
        appointment_request.save()
        
        return redirect('patient:view_appointments')
    
    context = {
        'depts': depts,
        'full_name': full_name,
        'patients': patients,
    }  
    return render(request, 'Patient/TakeAppointment.html', context)
from Patient.models import Appoinment_request


def reschedule_appointment(request, appointment_id):
    patient_id = request.session.get('patient_id')
    depts = Department.objects.all()
    patients = Patient.objects.get(id=patient_id)
    full_name = f"{patients.patient_first} {patients.patient_last}"
    original_appointment = Appoinment_request.objects.get(id=appointment_id)
    
    if request.method == 'POST':
        appointment_date = request.POST['appointment_date']
        department = request.POST['department']
        reason = request.POST['message']
        
        new_request = Appoinment_request.objects.create(
            patient=patients,
            datetime=appointment_date,
            department=Department.objects.get(id=department),
            reason=reason,
            status='Pending',
        )
        original_appointment.delete()
        original_appointment.save()
        
        
        new_request.save()
        return redirect('patient:view_appointments')
    
    context = {
        'depts': depts,
        'full_name': full_name,
        'patients': patients,
        'original_appointment': original_appointment,
    }
    return render(request, 'Patient/RescheduleAppointment.html', context)

def cancel_appointment(request, appointment_id):
    patient_id = request.session.get('patient_id')
    appointment = get_object_or_404(Appoinment_request, id=appointment_id, patient=patient_id)
    appointment.delete()
    return redirect('patient:view_appointments')

def view_appointments(request):
    patient_id = request.session['patient_id']
    patient = Patient.objects.get(id=patient_id)
    full_name = f"{patient.patient_first} {patient.patient_last}"

    approved_requests = Appoinment_request.objects.filter(patient=patient)

    context = {
        'approved_requests': approved_requests,
        'full_name': full_name,
    }
    
    return render(request, 'Patient/ViewAppoinmentRequest.html', context)



def view_appointment_schedule(request):
    patient_id = request.session['patient_id']
    patient = Patient.objects.get(id=patient_id)
    appointment_schedule = AppointmentScheduled.objects.filter(patient=patient)
    paid_appointments = Payment.objects.filter(
        appointment__in=appointment_schedule,
        payment_status='Completed'
    ).values_list('appointment_id', flat=True)
    context = {
        'appointment_schedule': appointment_schedule,
        'paid_appointments': list(paid_appointments),
    }
    return render(request, 'Patient/ViewAppointmentSchedule.html', context)


def view_prescription(request):
    
    patient_id = request.session['patient_id']
    patient_object = get_object_or_404(Patient, id=patient_id)
    
    prescriptions = Prescription.objects.filter(patient=patient_object )
    
    context = {
        'prescriptions': prescriptions,
    }
    
    return render(request, 'Patient/ViewPrescription.html', context)


def payment(request, appointment_id):
    appointment = get_object_or_404(AppointmentScheduled, id=appointment_id)
    if request.method == 'POST':
        payment_amount = request.POST.get('amount')
        
        # Create a new Payment object
        payment = Payment.objects.create(
            appointment=appointment,
            payment_amount=payment_amount,
        )
        payment.payment_status = 'Completed'
        payment.save()
        
        return redirect('patient:payment_success')
    context = {
        'appointment': appointment
    }
    
    return render(request,'Patient/Payment.html',context)

def payment_success(request):
    patient_id = request.session['patient_id']
    patient_object = get_object_or_404(Patient, id=patient_id)
    
    payment = Payment.objects.filter(appointment__patient=patient_object, payment_status='Completed').last()
    
    prescription = None
    
    if payment:
        try:
            prescription = Prescription.objects.filter(appointment=payment.appointment).last()
        except Prescription.DoesNotExist:
            prescription = None
    return render(request, 'Patient/PaymentSuccess.html', {
        'patient': patient_object,
        'payment': payment,
        'prescription': prescription
    })
    
    
def history(request):
    
    patient_id = request.session['patient_id']
    patient_object = get_object_or_404(Patient, id=patient_id)
    
    prescriptions = Prescription.objects.filter(patient=patient_object )
    
    context = {
        'prescriptions': prescriptions,
    }
    
    return render(request, 'Patient/History.html', context)


def logout(request):
    if 'patient_id' in request.session:
        del request.session['patient_id']
    return redirect('guest:index')

