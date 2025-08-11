from django.shortcuts import render, get_object_or_404,redirect
from Guest.models import Doctor, Patient
from .models import DoctorSchedule, Prescription
from Admin.models import AppointmentScheduled
# Create your views here.
def home_page(request):
    return render(request, 'Doctor/HomePage.html')

def schedule_date(request):
    doctor_id=request.session.get('doctor_id')
    doctor=get_object_or_404(Doctor,id=doctor_id)
   
    if(request.method=="POST"):
        weeks=request.POST.get("txt_schedule_dates")
        start_time=request.POST.get("start_time")
        endtime=request.POST.get("end_time")
        doctor=DoctorSchedule.objects.create(doctor=doctor,days_of_week=weeks,starting_time=start_time,end_time=endtime)
        doctor.save()
        return redirect("doctor:schedule_date")
    return render(request,'Doctor/DoctorSchedule.html')

def viewSchedules(request):
    doctor_id=request.session.get('doctor_id')
    doctor=get_object_or_404(Doctor,id=doctor_id)
    schedule=DoctorSchedule.objects.filter(doctor=doctor)
     
    context= {
        'schedule': schedule,
        }
    return render(request,'Doctor/ViewSchedule.html', context)



def view_appointment_schedule(request):
    appointment_schedule = AppointmentScheduled.objects.filter(schedule_status='Scheduled')
    context = {
        'appointment_schedule': appointment_schedule,
    }
    return render(request, 'Doctor/ViewAppointmentSchedule.html', context)


def pescription(request, appointment_id):
    doctor_id = request.session['doctor_id']
    doctor = get_object_or_404(Doctor, id=doctor_id)
    appointment = get_object_or_404(AppointmentScheduled, id=appointment_id)
    patient = appointment.patient
    
    if request.method == 'POST':
        date = request.POST['prescription_date']
        prescription_notes = request.POST['prescription_notes']
        
        pescription = Prescription.objects.create(
            appointment = appointment,
            doctor = doctor,
            patient = patient,
            date = date,
            notes = prescription_notes
        )
        pescription.save()
        
        appointment.schedule_status = 'Completed'
        appointment.save()
        return redirect('doctor:view_prescription', appointment_id=appointment_id)
        
    context = {
        'appointment': appointment,
    }
        
    return render(request, 'Doctor/Prescription.html', context)


def view_prescription(request, appointment_id):
    
    prescriptions = Prescription.objects.filter(appointment_id=appointment_id).order_by('-date')
    
    context = {
        'prescriptions': prescriptions,
    }
    
    return render(request, 'Doctor/ViewPrescription.html', context)


def history(request):
    doctor_id=request.session.get('doctor_id')
    doctor=get_object_or_404(Doctor,id=doctor_id)
    pescription = Prescription.objects.filter(doctor=doctor).order_by('-date')
    context = {
        'pescription': pescription,
        'doctor': doctor,
    }
    
    return render(request, 'Doctor/History.html', context)


def logout(request):
    if 'doctor_id' in request.session:
        del request.session['doctor_id']
    return redirect('guest:index')

    