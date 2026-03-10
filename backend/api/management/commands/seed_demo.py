from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from api.models import Event, Profile, Registration, Role


class Command(BaseCommand):
    help = "Seed the database with demo roles, users, events, and registrations."

    def handle(self, *args, **options):
        User = get_user_model()

        # Roles
        attendee_role, _ = Role.objects.get_or_create(
            name="attendee",
            defaults={"description": "Regular event attendee"},
        )
        organizer_role, _ = Role.objects.get_or_create(
            name="organizer",
            defaults={"description": "Event organizer"},
        )

        # Users
        admin_user, _ = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@example.com",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if not admin_user.password:
            admin_user.set_password("admin123")
            admin_user.save()

        organizer, _ = User.objects.get_or_create(
            username="organizer",
            defaults={
                "email": "organizer@example.com",
                "is_staff": True,
            },
        )
        if not organizer.password:
            organizer.set_password("organizer123")
            organizer.save()

        attendee, _ = User.objects.get_or_create(
            username="attendee",
            defaults={
                "email": "attendee@example.com",
            },
        )
        if not attendee.password:
            attendee.set_password("attendee123")
            attendee.save()

        # Profiles
        Profile.objects.get_or_create(
            user=organizer,
            defaults={"role": organizer_role, "bio": "Primary event organizer"},
        )
        Profile.objects.get_or_create(
            user=attendee,
            defaults={"role": attendee_role, "bio": "Loves attending events"},
        )

        # Events
        now = timezone.now()
        event1, _ = Event.objects.get_or_create(
            title="Django Conference 2026",
            defaults={
                "description": "A conference all about Django and Python.",
                "start_datetime": now + timedelta(days=7),
                "end_datetime": now + timedelta(days=7, hours=8),
                "location": "Online",
                "capacity": 200,
                "category": "conference",
            },
        )
        event2, _ = Event.objects.get_or_create(
            title="Local Python Meetup",
            defaults={
                "description": "Monthly meetup for local Python enthusiasts.",
                "start_datetime": now + timedelta(days=3),
                "end_datetime": now + timedelta(days=3, hours=2),
                "location": "Community Center",
                "capacity": 50,
                "category": "meetup",
            },
        )

        # Registrations
        Registration.objects.get_or_create(user=attendee, event=event1)
        Registration.objects.get_or_create(user=attendee, event=event2)

        self.stdout.write(self.style.SUCCESS("Demo data seeded successfully."))

