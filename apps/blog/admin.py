from django.contrib import admin
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import Category, Post, Quote, Tag


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ("name", "slug", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Post)
class PostAdmin(ModelAdmin):
    list_display = (
        "cover_thumbnail",
        "title",
        "category",
        "status",
        "is_featured",
        "reading_time",
        "published_at",
        "preview_action",
    )
    list_display_links = ("cover_thumbnail", "title")
    list_filter = ("status", "is_featured", "category", "published_at")
    search_fields = ("title", "excerpt", "content")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    date_hierarchy = "published_at"
    readonly_fields = ("preview_button", "reading_time", "created_at", "updated_at")
    actions = ["make_published", "make_draft", "mark_featured"]

    fieldsets = (
        ("Contenido principal", {
            "fields": ("preview_button", "title", "slug", "category", "tags", "excerpt", "content"),
        }),
        ("Imagen de portada", {
            "fields": ("cover_image", "cover_alt"),
        }),
        ("Publicación", {
            "fields": ("author", "status", "is_featured", "published_at", "reading_time"),
        }),
        ("SEO (Opcional)", {
            "classes": ("collapse",),
            "fields": ("meta_title", "meta_description"),
        }),
        ("Auditoría", {
            "classes": ("collapse",),
            "fields": ("created_at", "updated_at"),
        }),
    )

    @admin.display(description="Portada")
    def cover_thumbnail(self, obj):
        if obj.cover_image:
            return format_html(
                '<img src="{}" style="width:48px;height:36px;object-fit:cover;border-radius:6px;" />',
                obj.cover_image.url,
            )
        return "—"

    @admin.display(description="Vista previa")
    def preview_action(self, obj):
        if obj.slug:
            url = reverse("blog:post_preview", kwargs={"slug": obj.slug})
            return format_html(
                '<a href="{}" target="_blank" style="color:#c26d2d;font-weight:600;text-decoration:none;">Ver borrador ↗</a>',
                url,
            )
        return "—"

    @admin.display(description="Previsualización")
    def preview_button(self, obj):
        if obj.pk and obj.slug:
            url = reverse("blog:post_preview", kwargs={"slug": obj.slug})
            return format_html(
                '<a href="{}" target="_blank" style="display:inline-block;padding:8px 14px;background:#c26d2d;color:#fff;border-radius:8px;font-weight:600;text-decoration:none;">'
                'Previsualizar antes de publicar ↗</a>',
                url,
            )
        return "Guarda el artículo primero (puede ser como Borrador) para habilitar la vista previa."

    @admin.action(description="Publicar artículos seleccionados")
    def make_published(self, request, queryset):
        now = timezone.now()
        queryset.filter(published_at__isnull=True).update(
            status=Post.Status.PUBLISHED,
            published_at=now,
        )
        queryset.update(status=Post.Status.PUBLISHED)

    @admin.action(description="Pasar a borrador")
    def make_draft(self, request, queryset):
        queryset.update(status=Post.Status.DRAFT)

    @admin.action(description="Marcar como destacado en inicio")
    def mark_featured(self, request, queryset):
        queryset.update(is_featured=True)

    def get_changeform_initial_data(self, request):
        return {"author": request.user.pk}


@admin.register(Quote)
class QuoteAdmin(ModelAdmin):
    list_display = ("short_text", "author_name", "category", "is_featured", "is_published", "created_at")
    list_filter = ("is_featured", "is_published", "category")
    search_fields = ("text", "author_name")
    actions = ["mark_featured", "publish_quotes", "unpublish_quotes"]

    @admin.display(description="Frase")
    def short_text(self, obj):
        return obj.text[:75] + ("..." if len(obj.text) > 75 else "")

    @admin.action(description="Destacar en inicio")
    def mark_featured(self, request, queryset):
        queryset.update(is_featured=True)

    @admin.action(description="Publicar frases seleccionadas")
    def publish_quotes(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description="Ocultar frases seleccionadas")
    def unpublish_quotes(self, request, queryset):
        queryset.update(is_published=False)
