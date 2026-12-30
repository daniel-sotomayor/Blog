import math
from django.contrib.auth import get_user_model
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.html import strip_tags
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

User = get_user_model()


def _generate_unique_slug(model_class, value: str, instance_pk=None) -> str:
    """Genera un slug único añadiendo un sufijo numérico si ya existe."""
    base_slug = slugify(value) or "entrada"
    slug = base_slug
    counter = 1
    qs = model_class.objects.all()
    if instance_pk:
        qs = qs.exclude(pk=instance_pk)
    while qs.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug


class Category(models.Model):
    """Categoría temática para clasificar artículos y frases."""

    name = models.CharField(max_length=80, unique=True, verbose_name="Nombre")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, verbose_name="Descripción")
    is_active = models.BooleanField(default=True, verbose_name="Activa")

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _generate_unique_slug(Category, self.name, self.pk)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:category_list", kwargs={"slug": self.slug})


class Tag(models.Model):
    """Etiqueta transversal para artículos."""

    name = models.CharField(max_length=50, unique=True, verbose_name="Nombre")
    slug = models.SlugField(max_length=70, unique=True, blank=True)

    class Meta:
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _generate_unique_slug(Tag, self.name, self.pk)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:tag_list", kwargs={"slug": self.slug})


class PublishedPostManager(models.Manager):
    """Manager que devuelve únicamente artículos publicados."""

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(status=Post.Status.PUBLISHED, published_at__lte=timezone.now())
        )


class Post(models.Model):
    """Artículo o reflexión motivacional."""

    class Status(models.TextChoices):
        DRAFT = "draft", "Borrador"
        PUBLISHED = "published", "Publicado"

    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    excerpt = models.TextField(
        max_length=320,
        verbose_name="Resumen / Bajada",
        help_text="Breve descripción mostrada en las tarjetas y al compartir en redes.",
    )
    content = CKEditor5Field("Contenido", config_name="extends")
    cover_image = models.ImageField(
        upload_to="posts/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="Imagen de portada",
    )
    cover_alt = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Texto alternativo de imagen (SEO)",
    )
    author = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="posts",
        verbose_name="Autor",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="posts",
        verbose_name="Categoría",
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="posts",
        verbose_name="Etiquetas",
    )
    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Estado",
    )
    is_featured = models.BooleanField(default=False, verbose_name="Destacado en inicio")
    reading_time = models.PositiveSmallIntegerField(
        default=1,
        editable=False,
        verbose_name="Minutos de lectura",
    )
    published_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Fecha de publicación",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Creado el")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Actualizado el")

    # Campos SEO opcionales
    meta_title = models.CharField(
        max_length=70,
        blank=True,
        verbose_name="Meta título (SEO)",
    )
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        verbose_name="Meta descripción (SEO)",
    )

    objects = models.Manager()
    published = PublishedPostManager()

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"
        ordering = ["-published_at", "-created_at"]
        indexes = [
            models.Index(fields=["status", "-published_at"]),
            models.Index(fields=["slug"]),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _generate_unique_slug(Post, self.title, self.pk)

        if self.status == self.Status.PUBLISHED and self.published_at is None:
            self.published_at = timezone.now()

        plain_text = strip_tags(self.content or "")
        word_count = len(plain_text.split())
        self.reading_time = max(1, math.ceil(word_count / 200))

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:post_detail", kwargs={"slug": self.slug})


class Quote(models.Model):
    """Frase motivacional corta con imagen opcional."""

    text = models.TextField(max_length=500, verbose_name="Frase")
    author_name = models.CharField(
        max_length=120,
        default="Anónimo",
        verbose_name="Autor de la frase",
    )
    image = models.ImageField(
        upload_to="quotes/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="Imagen opcional",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="quotes",
        verbose_name="Categoría",
    )
    is_featured = models.BooleanField(default=False, verbose_name="Destacar en inicio")
    is_published = models.BooleanField(default=True, verbose_name="Publicada")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Creada el")

    class Meta:
        verbose_name = "Frase motivacional"
        verbose_name_plural = "Frases motivacionales"
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        preview = self.text[:60] + ("..." if len(self.text) > 60 else "")
        return f'"{preview}" — {self.author_name}'
