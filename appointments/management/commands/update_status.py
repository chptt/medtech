from django.core.management.base import BaseCommand
from appointments.utils import update_appointment_status

class Command(BaseCommand):
    help = 'Update appointment statuses based on time and check-in'

    def handle(self, *args, **kwargs):
        update_appointment_status()
        self.stdout.write(self.style.SUCCESS('Appointment statuses updated.'))
