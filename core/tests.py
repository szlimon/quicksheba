from django.test import TestCase
from django.urls import reverse

from .views import SERVICES


class HomePageTests(TestCase):
    def test_home_page_opens(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/home.html')

    def test_home_page_shows_every_service(self):
        response = self.client.get(reverse('home'))
        for service in SERVICES:
            self.assertContains(response, service['name'])
