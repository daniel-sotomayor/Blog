from django.conf import settings
from django.db import migrations
from django.utils import timezone


DEMO_POSTS = [
    {
        "title": "La regla de los 2 minutos para vencer la procrastinación",
        "slug": "regla-de-los-2-minutos-vencer-procrastinacion",
        "category_slug": "habitos-y-disciplina",
        "excerpt": "Cuando una tarea parece enorme, nuestro cerebro busca excusas. Aprende a reducir la fricción inicial dando un paso tan pequeño que sea imposible posponer.",
        "content": (
            "<p>Postergar rara vez es un problema de pereza; casi siempre es una respuesta emocional "
            "ante la incomodidad o la magnitud de una tarea.</p>"
            "<h2>¿Cómo aplicar la regla?</h2>"
            "<p>Si quieres leer más, proponte leer solo una página. Si quieres entrenar, ponte las zapatillas. "
            "<strong>El objetivo no es terminar hoy, sino romper la inercia.</strong></p>"
            "<blockquote>La acción precede a la motivación, no al revés.</blockquote>"
            "<p>Empieza hoy con dos minutos dedicados a aquello que llevas días posponiendo.</p>"
        ),
        "is_featured": True,
        "tags": ["constancia", "productividad", "enfoque"],
    },
    {
        "title": "Cómo encontrar calma en medio de semanas intensas",
        "slug": "encontrar-calma-en-semanas-intensas",
        "category_slug": "mindfulness-y-calma",
        "excerpt": "No necesitas una hora libre para recuperar tu centro. Tres micro-pausas conscientes al día pueden transformar tu claridad mental.",
        "content": (
            "<p>Vivimos saltando de una notificación a otra, confundiendo velocidad con progreso.</p>"
            "<h2>Tres pausas de 60 segundos</h2>"
            "<ul><li>Respira profundo antes de abrir tu primera reunión o tarea.</li>"
            "<li>Almorzar sin pantallas durante diez minutos.</li>"
            "<li>Cerrar el día anotando una cosa por la que sientas gratitud.</li></ul>"
            "<p>La calma no es ausencia de movimiento, sino presencia en lo que haces.</p>"
        ),
        "is_featured": False,
        "tags": ["bienestar", "gratitud"],
    },
    {
        "title": "Pequeños pasos diarios: el interés compuesto de tus hábitos",
        "slug": "pequenos-pasos-diarios-interes-compuesto",
        "category_slug": "crecimiento-personal",
        "excerpt": "Mejorar un 1% cada día parece invisible al principio, pero al cabo de unos meses construye resultados extraordinarios.",
        "content": (
            "<p>Muchas personas abandonan sus metas porque esperan cambios drásticos en la primera semana.</p>"
            "<h2>Confía en el proceso acumulativo</h2>"
            "<p>Cada página leída, cada caminata corta y cada conversación honesta suman. "
            "No subestimes el valor de lo que haces con constancia cuando nadie está mirando.</p>"
        ),
        "is_featured": False,
        "tags": ["constancia", "resiliencia", "superacion"],
    },
]

DEMO_QUOTES = [
    ("No tienes que ver toda la escalera, solo da el primer paso.", "Martin Luther King Jr.", "motivacion-diaria", True),
    ("La disciplina es elegir entre lo que quieres ahora y lo que más quieres.", "Abraham Lincoln", "habitos-y-disciplina", True),
    ("Donde pones tu atención, pones tu energía.", "Anónimo", "mindfulness-y-calma", True),
    ("Cada día es una nueva oportunidad para cambiar tu historia.", "Anónimo", "proposito-y-metas", True),
]


def seed_demo_content(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    Category = apps.get_model("blog", "Category")
    Tag = apps.get_model("blog", "Tag")
    Post = apps.get_model("blog", "Post")
    Quote = apps.get_model("blog", "Quote")

    author = User.objects.filter(is_staff=True).first()
    if not author:
        return

    now = timezone.now()
    for item in DEMO_POSTS:
        category = Category.objects.filter(slug=item["category_slug"]).first() or Category.objects.first()
        if not category:
            continue
        post, created = Post.objects.get_or_create(
            slug=item["slug"],
            defaults={
                "title": item["title"],
                "excerpt": item["excerpt"],
                "content": item["content"],
                "author": author,
                "category": category,
                "status": "published",
                "is_featured": item["is_featured"],
                "reading_time": 2,
                "published_at": now,
            },
        )
        if created:
            tags = Tag.objects.filter(slug__in=item["tags"])
            post.tags.set(tags)

    for text, author_name, cat_slug, featured in DEMO_QUOTES:
        category = Category.objects.filter(slug=cat_slug).first()
        Quote.objects.get_or_create(
            text=text,
            defaults={
                "author_name": author_name,
                "category": category,
                "is_featured": featured,
                "is_published": True,
            },
        )


def unseed_demo_content(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    Quote = apps.get_model("blog", "Quote")
    Post.objects.filter(slug__in=[p["slug"] for p in DEMO_POSTS]).delete()
    Quote.objects.filter(text__in=[q[0] for q in DEMO_QUOTES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0002_seed_categories_and_tags"),
        ("core", "0002_create_default_admin"),
    ]

    operations = [
        migrations.RunPython(seed_demo_content, unseed_demo_content),
    ]
