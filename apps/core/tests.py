from django.test import TestCase
from django.urls import reverse


class CoreViewsTests(TestCase):
    def test_home_about_and_legal_pages(self):
        for route in ("core:home", "core:about", "core:privacy", "core:cookies", "core:legal"):
            res = self.client.get(reverse(route))
            self.assertEqual(res.status_code, 200)

    def test_custom_admin_login_page_and_demo_user(self):
        res = self.client.get("/admin/login/")
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "login-bg-carousel")
        self.assertContains(res, "demo_editor")
