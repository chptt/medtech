from django.shortcuts import render, redirect
from .models import Patient
from .forms import PatientForm  # We'll create this next

def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('staff_home')  # Or wherever you want to go after saving
    else:
        form = PatientForm()
    return render(request, 'patients/add.html', {'form': form})
