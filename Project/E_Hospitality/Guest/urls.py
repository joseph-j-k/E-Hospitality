from django.urls import path
from . import views


app_name = 'guest'

urlpatterns = [
    path('', views.index, name='index'),
    path('resources/', views.resources, name='resources'),
    path('patient/', views.patient_register, name='patient_register'),
    path('doctor/', views.doctor_register, name='doctor_register'),
    path('login/', views.login, name='login'),
]