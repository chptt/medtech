from django.urls import path
from .views import appointment_list, check_in_appointment,create_appointment



urlpatterns = [
    path('list/', appointment_list, name='appointment_list'),
    path('checkin/<int:appointment_id>/', check_in_appointment, name='check_in'),
    path('create/', create_appointment, name='create_appointment'),
]
