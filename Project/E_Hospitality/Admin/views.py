from django.shortcuts import render, redirect, get_object_or_404
from .models import Admin, Department, AppointmentScheduled
from Patient.models import Appoinment_request
from Guest.models import Doctor, Patient
from Doctor.models import DoctorSchedule
from django.http import JsonResponse
# Create your views here.
def admin_register(request):
    if request.method == 'POST':
        name = request.POST['txt_username']
        email = request.POST['txt_email']
        contact = request.POST['txt_contact']
        password = request.POST['txt_password']
        
        admin = Admin.objects.create(
            admin_name = name,
            admin_email = email,
            admin_contact = contact,
            admin_password = password
        )
        admin.save()
        return redirect('adminpanel:admin_register')
    return render(request, 'Admin/AdminRegistration.html')

def admin_dashboard(request):
    doctors=Doctor.objects.all()
    context={"doctors":doctors}
    return render(request, 'Admin/Dashboard.html',context)

def department(request):
    if request.method == 'POST':
        department_name = request.POST.get('txt_department_name')
        
        department = Department.objects.create(
            department_name = department_name
        )
        department.save()
    return render(request, 'Admin/Department.html')


def view_pending_requests(request):
    pending_requests = Appoinment_request.objects.filter(status='Pending')
    return render(request, 'Admin/PendingRequests.html', {'requests': pending_requests})

def doctor_schedules(request):
    schedule=DoctorSchedule.objects.all()
    return render(request,'Admin/ViewSchedule.html',{"schedule":schedule})


def view_doctor_list(request):
    doctors = Doctor.objects.all()
    context = {
        'doctors': doctors,
    }
    return render(request, 'Admin/DoctorList.html', context)

def pending_appointment(request):
    appointment_request_list = Appoinment_request.objects.filter(status='Pending')
    patient = Patient.objects.all()
    schedule=AppointmentScheduled.objects.filter(patient__in=patient)
    context = {
        'request_list': appointment_request_list,
        'patient': patient,
        'schedule': schedule,
    }
    return render(request, 'Admin/PendingRequest.html', context)

def approved_appointment(request):
    appointment_request_list = Appoinment_request.objects.filter(status='Approved')
    patient = Patient.objects.all()
    schedule=AppointmentScheduled.objects.filter(patient__in=patient)
    context = {
        'request_list': appointment_request_list,
        'patient': patient,
        'schedule': schedule,
    }
    return render(request, 'Admin/ApprovedRequest.html', context)

def schedule_appointment(request, request_id):
    appointment_request = Appoinment_request.objects.get(id=request_id)
    patient = appointment_request.patient = Patient.objects.get(id=appointment_request.patient_id)
    departments = Department.objects.all()
    doctors = Doctor.objects.filter(department=appointment_request.department)
    
    if request.method == 'POST':
        date = request.POST['appointment_date']
        consultationFee = request.POST['consultationFee']
        doctor_id = request.POST['doctor_id']
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        appointment_request.status = 'Approved'
        appointment_request.save()
        
        schedule = AppointmentScheduled.objects.create(
            request = appointment_request, 
            doctor = doctor,
            patient = patient,
            date = date,
            consultation_fee = consultationFee,
            schedule_status = 'Scheduled'
        )
        schedule.save()
        return redirect('adminpanel:view_appointment_schedule')
    
    context = {
        'appointment_request': appointment_request,
        'departments': departments,
        'doctors': doctors,
        'doctor_schedules': doctor_schedules,
    }

    return render(request, 'Admin/ScheduleAppointment.html', context)


def get_doctors(request):
    dept_id = request.GET.get('dept_id')
    doctor = Doctor.objects.filter(department_id=dept_id)
    context = {
        'doctors': doctor,
    }
    return render(request, 'Admin/AjaxDoctors.html', context)


def get_doctor_schedule(request):
    doctor_id = request.GET.get('doctor_id')
    schedule = DoctorSchedule.objects.get(doctor_id=doctor_id)
    return JsonResponse({
        'days_of_week': schedule.days_of_week,
        'starting_time': schedule.starting_time,
        'end_time': schedule.end_time
    })
    
    
def view_appointment_schedule(request):
    appointment_schedule = AppointmentScheduled.objects.all()
    context = {
        'appointment_schedule': appointment_schedule,
    }
    return render(request, 'Admin/ViewAppointmentSchedule.html', context)


def logout(request):
    if 'admin_id' in request.session:
        del request.session['admin_id']
    return redirect('guest:index')

