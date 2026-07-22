from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the initial superuser if one does not already exist."

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)
        parser.add_argument("--email", required=True)
        parser.add_argument("--password", required=True)

    def handle(self, *args, **options):
        user_model = get_user_model()

        if user_model.objects.filter(is_superuser=True).exists():
            self.stdout.write("✅ Superuser already exists, skipping.")
            return

        user_model.objects.create_superuser(
            username=options["username"],
            email=options["email"],
            password=options["password"],
        )

        self.stdout.write(
            self.style.SUCCESS(f"✅ Superuser '{options['username']}' created.")
        )
