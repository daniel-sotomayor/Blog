from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category, Post, Quote, Tag

User = get_user_model()


class BlogTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="editor", password="password123")
        self.category, _ = Category.objects.get_or_create(name="Motivación Diaria")
        self.tag, _ = Tag.objects.get_or_create(name="hábitos")
        self.published_post = Post.objects.create(
            title="El poder de empezar pequeño",
            excerpt="Una reflexión sobre cómo dar el primer paso.",
            content="<p>" + ("palabra " * 250) + "</p>",
            author=self.user,
            category=self.category,
            status=Post.Status.PUBLISHED,
            is_featured=True,
        )
        self.published_post.tags.add(self.tag)
        self.draft_post = Post.objects.create(
            title="Borrador privado",
            excerpt="No debe verse aún.",
            content="<p>Contenido en progreso.</p>",
            author=self.user,
            category=self.category,
            status=Post.Status.DRAFT,
        )
        self.quote = Quote.objects.create(
            text="La disciplina es el puente entre metas y logros.",
            author_name="Jim Rohn",
            category=self.category,
            is_featured=True,
            is_published=True,
        )

    def test_slug_and_reading_time_generated(self):
        self.assertEqual(self.published_post.slug, "el-poder-de-empezar-pequeno")
        self.assertGreaterEqual(self.published_post.reading_time, 2)
        self.assertIsNotNone(self.published_post.published_at)

    def test_post_list_only_shows_published(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "El poder de empezar pequeño")
        self.assertNotContains(response, "Borrador privado")

    def test_draft_post_returns_404(self):
        response = self.client.get(reverse("blog:post_detail", kwargs={"slug": self.draft_post.slug}))
        self.assertEqual(response.status_code, 404)

    def test_draft_preview_requires_staff(self):
        preview_url = reverse("blog:post_preview", kwargs={"slug": self.draft_post.slug})
        anon_res = self.client.get(preview_url)
        self.assertEqual(anon_res.status_code, 302)

        self.client.force_login(self.user)
        non_staff_res = self.client.get(preview_url)
        self.assertEqual(non_staff_res.status_code, 403)

        self.user.is_staff = True
        self.user.save()
        staff_res = self.client.get(preview_url)
        self.assertEqual(staff_res.status_code, 200)
        self.assertContains(staff_res, "Modo Vista Previa")

    def test_published_post_detail_and_category_filter(self):
        detail_res = self.client.get(self.published_post.get_absolute_url())
        self.assertEqual(detail_res.status_code, 200)
        cat_res = self.client.get(self.category.get_absolute_url())
        self.assertEqual(cat_res.status_code, 200)
        self.assertContains(cat_res, self.published_post.title)

    def test_quote_list(self):
        response = self.client.get(reverse("blog:quote_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jim Rohn")
