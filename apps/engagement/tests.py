from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, NewsletterSubscriber


class EngagementTests(TestCase):
    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("engagement:contact"),
            {
                "name": "Ana Pérez",
                "email": "ana@example.com",
                "subject": "Saludo",
                "message": "Excelente blog.",
                "website": "",
                "accept_privacy": "on",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_honeypot_blocks_spam(self):
        response = self.client.post(
            reverse("engagement:contact"),
            {
                "name": "Bot",
                "email": "bot@spam.com",
                "subject": "Spam",
                "message": "Compra ahora",
                "website": "http://spam.com",
                "accept_privacy": "on",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_newsletter_subscribe_and_unsubscribe(self):
        res = self.client.post(
            reverse("engagement:subscribe"),
            {"email": "lector@example.com"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json()["ok"])
        sub = NewsletterSubscriber.objects.get(email="lector@example.com")
        self.assertTrue(sub.is_active)

        unsub_res = self.client.get(
            reverse("engagement:unsubscribe", kwargs={"token": sub.unsubscribe_token})
        )
        self.assertEqual(unsub_res.status_code, 200)
        sub.refresh_from_db()
        self.assertFalse(sub.is_active)
