from django.shortcuts import get_object_or_404, redirect,render
from .models import Appointment,Patient,Doctor
from django.utils import timezone
from django.shortcuts import render
from .forms import AppointmentForm

def check_in_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.checked_in = True
    appointment.save()
    return redirect('appointment_list')  # or wherever you want to go after check-in
def appointment_list(request):
    appointments = Appointment.objects.filter(date__gte=timezone.now().date()).order_by('date', 'time')
    return render(request, 'appointments/list.html', {'appointments': appointments})

def create_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/create.html', {'form': form})
