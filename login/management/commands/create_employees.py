from django.core.management.base import BaseCommand
from login.models import User
from django.utils import timezone

class Command(BaseCommand):
    help = 'Create 20 dummy employees'

    def handle(self, *args, **kwargs):
        for i in range(1, 21):
            user = User.objects.create_user(
                email=f"employee{i}@example.com",
                password=f"Employee{i}@12345",
                fullname=f"Employee {i}",
                phone=f"12345678{i:02d}",
                profile="profile/default.png",
                is_staff=True
            )
        self.stdout.write(self.style.SUCCESS('Successfully created 20 employees'))
