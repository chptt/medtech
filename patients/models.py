from django.db import models

class Patient(models.Model):
    patient_id = models.CharField(max_length=20, unique=True, editable=False)
    name = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    guardian_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.patient_id:
            last_patient = Patient.objects.order_by('-id').first()
            next_id = 1 if not last_patient else last_patient.id + 1
            self.patient_id = f"PID{next_id:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_id} - {self.name}"



