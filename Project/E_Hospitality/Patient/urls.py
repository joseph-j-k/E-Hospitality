from django.urls import path
from . import views


app_name = 'patient'

urlpatterns = [
    path('home_page/', views.home_page, name='home_page'),
    path('take_appointment/', views.take_appointment, name='take_appointment'),
    path('view_appointments/', views.view_appointments, name='view_appointments'),
    path('view_appointment_schedule/', views.view_appointment_schedule, name='view_appointment_schedule'),
    path('reschedule/<int:appointment_id>/', views.reschedule_appointment, name='reschedule'),
    path('cancel_appointment/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    path('view_prescription/', views.view_prescription, name='view_prescription'),
    path('payment/<int:appointment_id>/', views.payment, name='payment'),
    path('payment_success/', views.payment_success, name='payment_success'),
    path('history/', views.history, name='history'),
    path('logout/', views.logout, name='logout'),
]