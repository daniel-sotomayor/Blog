from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .models import Category, Post, Quote, Tag


class PostListView(ListView):
    """Listado paginado de artículos con búsqueda y filtros por categoría/etiqueta."""

    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 9

    def get_queryset(self):
        qs = Post.published.select_related("author", "category").prefetch_related("tags")

        category_slug = self.kwargs.get("slug") if "categoria" in self.request.path else None
        tag_slug = self.kwargs.get("slug") if "etiqueta" in self.request.path else None

        if category_slug:
            self.active_category = get_object_or_404(Category, slug=category_slug, is_active=True)
            qs = qs.filter(category=self.active_category)
        else:
            self.active_category = None

        if tag_slug:
            self.active_tag = get_object_or_404(Tag, slug=tag_slug)
            qs = qs.filter(tags=self.active_tag)
        else:
            self.active_tag = None

        query = self.request.GET.get("q", "").strip()
        if query:
            qs = qs.filter(
                Q(title__icontains=query)
                | Q(excerpt__icontains=query)
                | Q(content__icontains=query)
            )
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_category"] = getattr(self, "active_category", None)
        context["active_tag"] = getattr(self, "active_tag", None)
        context["search_query"] = self.request.GET.get("q", "").strip()
        context["categories"] = Category.objects.filter(is_active=True)
        return context


class PostDetailView(DetailView):
    """Vista de lectura de un artículo publicado con artículos relacionados."""

    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return Post.published.select_related("author", "category").prefetch_related("tags")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_posts"] = (
            Post.published.select_related("category")
            .filter(category=self.object.category)
            .exclude(pk=self.object.pk)[:3]
        )
        return context


class PostPreviewView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    """Vista previa de artículos (incluyendo borradores) solo para editores/staff."""

    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def test_func(self):
        return self.request.user.is_staff

    def get_queryset(self):
        return Post.objects.select_related("author", "category").prefetch_related("tags")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_preview"] = True
        context["related_posts"] = (
            Post.published.select_related("category")
            .filter(category=self.object.category)
            .exclude(pk=self.object.pk)[:3]
        )
        return context


class QuoteListView(ListView):
    """Galería paginada de frases motivacionales."""

    model = Quote
    template_name = "blog/quote_list.html"
    context_object_name = "quotes"
    paginate_by = 12

    def get_queryset(self):
        qs = Quote.objects.filter(is_published=True).select_related("category")
        category_slug = self.request.GET.get("categoria", "").strip()
        if category_slug:
            qs = qs.filter(category__slug=category_slug)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter(is_active=True)
        context["selected_category"] = self.request.GET.get("categoria", "").strip()
        return context
