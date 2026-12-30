import os
from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_default_admin(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)

    username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "DTSR-dev")
    password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "dtsr-dev")
    email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@reflexiones.local")

    if not User.objects.filter(username=username).exists():
        User.objects.create(
            username=username,
            email=email,
            password=make_password(password),
            is_staff=True,
            is_superuser=True,
            is_active=True,
        )


def remove_default_admin(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "DTSR-dev")
    User.objects.filter(username=username).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        migrations.RunPython(create_default_admin, remove_default_admin),
    ]
