from django.db import migrations
from django.utils.text import slugify


DEFAULT_CATEGORIES = [
    ("Motivación Diaria", "Impulso y energía positiva para comenzar cada día con propósito."),
    ("Hábitos y Disciplina", "Estrategias prácticas para vencer la procrastinación y mantener la constancia."),
    ("Mindfulness y Calma", "Reflexiones para reducir el ruido mental y vivir el presente."),
    ("Crecimiento Personal", "Ideas para fortalecer tu mentalidad, confianza y aprendizaje continuo."),
    ("Propósito y Metas", "Claridad para definir objetivos reales y avanzar paso a paso."),
]

DEFAULT_TAGS = [
    "constancia",
    "resiliencia",
    "gratitud",
    "enfoque",
    "productividad",
    "bienestar",
    "autoestima",
    "superación",
]


def seed_taxonomy(apps, schema_editor):
    Category = apps.get_model("blog", "Category")
    Tag = apps.get_model("blog", "Tag")

    for name, description in DEFAULT_CATEGORIES:
        slug = slugify(name)
        Category.objects.get_or_create(
            slug=slug,
            defaults={"name": name, "description": description, "is_active": True},
        )

    for tag_name in DEFAULT_TAGS:
        slug = slugify(tag_name)
        Tag.objects.get_or_create(
            slug=slug,
            defaults={"name": tag_name},
        )


def unseed_taxonomy(apps, schema_editor):
    Category = apps.get_model("blog", "Category")
    Tag = apps.get_model("blog", "Tag")
    Category.objects.filter(slug__in=[slugify(n) for n, _ in DEFAULT_CATEGORIES]).delete()
    Tag.objects.filter(slug__in=[slugify(t) for t in DEFAULT_TAGS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_taxonomy, unseed_taxonomy),
    ]
