from django.contrib import admin
from .views import staff_home
from django.urls import path, include
from django.shortcuts import redirect  # ✅ Make sure this is imported

urlpatterns = [
    path('', lambda request: redirect('staff_home')),  # ✅ Redirect homepage
    path('staff/', staff_home, name='staff_home'),
    path('admin/', admin.site.urls),
    path('appointments/', include('appointments.urls')),
    path('patients/', include('patients.urls')),

]
