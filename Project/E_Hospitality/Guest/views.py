from django.shortcuts import render,redirect
from . import views
from django.contrib import auth
from .models import Patient, Doctor
from Admin.models import Admin, Department
from django.contrib import messages

# Create your views here.

def index(request):
    return render(request, 'Main/index.html')


def patient_register(request):
    if request.method == 'POST':
        first_name = request.POST["first_name"]
        last_name = request.POST["last_name"]
        dob = request.POST["dob"]
        gender = request.POST["gender"]
        contact = request.POST["phone"]
        email = request.POST["email"]
        address = request.POST["address"]
        blood_group = request.POST["blood_group"]
        photo = request.FILES["photo"]
        password = request.POST["password"]
        
        if Patient.objects.filter(patient_email=email).exists():
            messages.info(request, 'Email already exists')
            return redirect('guest:patient_register')
        else:
            patient = Patient.objects.create(
                patient_first = first_name,
                patient_last = last_name,
                patient_dob = dob,
                patient_gender = gender,
                patient_email = email,
                patient_contact = contact,
                patient_address = address,
                patient_blood_group = blood_group,
                patient_photo = photo,
                patient_password = password   
            )
            patient.save()
            messages.info(request, 'Patient Registered Successfully')
            return redirect('guest:patient_register')
    else:
        return render(request, 'Guest/PatientRegistration.html')
    
    

def doctor_register(request):

    departments = Department.objects.all()
    context = {
        'departments': departments
    }
    
    if request.method == 'POST':
        first_name = request.POST["firstName"]
        last_name = request.POST["lastName"]
        email = request.POST["email"]
        password = request.POST["password"]
        department_id = request.POST["department"]
        department = Department.objects.get(id=department_id)
        qualification = request.POST["qualification"]
        experience = request.POST["experience"]
        
        doctor = Doctor.objects.create(
            doctor_first=first_name,
            doctor_last=last_name,
            doctor_email=email,
            doctor_password=password,
            department=department,
            doctor_qualification=qualification,
            doctor_experience=experience,
        )
        print(doctor)
        doctor.save()
        messages.info(request, 'Doctor Registered Successfully')
        return redirect('guest:doctor_register')
        
    else:    
        return render(request, 'Guest/DoctorRegistration.html', context)



    


def login(request):
    if request.method == 'POST':
        email = request.POST['useremail']
        password = request.POST['password']
        
        user_is_patient = Patient.objects.filter(patient_email=email, patient_password=password).exists()
        user_is_admin = Admin.objects.filter(admin_email=email, admin_password=password).exists()
        user_is_doctor = Doctor.objects.filter(doctor_email=email, doctor_password=password).exists()
        
        
        if user_is_patient:
            patient = Patient.objects.get(patient_email=email)
            request.session['patient_id'] = patient.id
            request.session['patient_name'] = f"{patient.patient_first} {patient.patient_last}"
            return redirect('patient:home_page')
        
        elif user_is_admin:
            admin = Admin.objects.get(admin_email=email)
            request.session['admin_id'] = admin.id
            request.session['admin_name'] = admin.admin_name
            return redirect('adminpanel:admin_dashboard')
        
        elif user_is_doctor:
            doctor = Doctor.objects.get(doctor_email=email)
            request.session['doctor_id'] = doctor.id
            request.session['doctor_name'] = f"{doctor.doctor_first} {doctor.doctor_last}"
            return redirect('doctor:home_page')
            
            
    return render(request, 'Guest/Login.html')


def resources(request):
    return render(request, 'Main/resources.html')


