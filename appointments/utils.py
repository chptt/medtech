from django.utils import timezone
from .models import Appointment

def update_appointment_status():
    now = timezone.now()
    appointments = Appointment.objects.filter(status='Scheduled', date__lte=now.date())

    for appt in appointments:
        appt_datetime = timezone.datetime.combine(appt.date, appt.time)
        appt_datetime = timezone.make_aware(appt_datetime)

        if appt_datetime <= now:
            appt.status = 'Completed' if appt.checked_in else 'Cancelled'
            appt.save()
