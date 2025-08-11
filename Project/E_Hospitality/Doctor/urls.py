from django.urls import path
from . import views


app_name = 'doctor'

urlpatterns = [
    path('home_page/', views.home_page, name='home_page'),
    path('schedule/',views.schedule_date,name="schedule_date"),
    path('viewSchedule/',views.viewSchedules,name="view_schedule"),
    path('view_appointment_schedule/', views.view_appointment_schedule, name='view_appointment_schedule'),
    path('pescription/<int:appointment_id>/', views.pescription, name='pescription'),
    path('view_prescription/<int:appointment_id>/', views.view_prescription, name='view_prescription'),
    path('history/', views.history, name='history'),
    path('logout/', views.logout, name='logout'),
]