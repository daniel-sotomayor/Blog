from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_demo_user(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")

    demo_group, _ = Group.objects.get_or_create(name="Editores Demo")
    blog_perms = Permission.objects.filter(
        content_type__app_label="blog",
        content_type__model__in=["post", "quote", "category", "tag"],
    )
    if blog_perms.exists():
        demo_group.permissions.set(blog_perms)

    demo_user, created = User.objects.get_or_create(
        username="demo_editor",
        defaults={
            "email": "demo@reflexiones.local",
            "first_name": "Editor",
            "last_name": "Demo",
            "password": make_password("Demo2026!"),
            "is_staff": True,
            "is_superuser": False,
            "is_active": True,
        },
    )
    demo_user.groups.add(demo_group)


def remove_demo_user(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    Group = apps.get_model("auth", "Group")
    User.objects.filter(username="demo_editor").delete()
    Group.objects.filter(name="Editores Demo").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_create_default_admin"),
        ("blog", "0002_seed_categories_and_tags"),
    ]

    operations = [
        migrations.RunPython(create_demo_user, remove_demo_user),
    ]
