from django.urls import path
from . import views
app_name = 'adminpanel'
urlpatterns = [
    path('admin_register/', views.admin_register, name='admin_register'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('department/', views.department, name='department'),
    path('pending_appointment/', views.pending_appointment, name='pending_appointment'),
    path('approved_appointment/', views.approved_appointment, name='approved_appointment'),
    path('doctorSchedules/',views.doctor_schedules,name="doctorSchedule"),
    path('view_doctor_list/', views.view_doctor_list, name='view_doctor_list'),
    path('schedule/<int:request_id>/',  views.schedule_appointment, name='schedule_appointment'),
    path('get-doctors/', views.get_doctors, name='get_doctors'),
    path('get-doctor-schedule/', views.get_doctor_schedule, name='get_doctor_schedule'),
    path('view_appointment_schedule/', views.view_appointment_schedule, name='view_appointment_schedule'),
    path('logout/', views.logout, name='logout'),

]