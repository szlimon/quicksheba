from django.test import TestCase
from django.urls import reverse

from .models import Service


class HomePageTests(TestCase):
    def test_home_page_shows_first_five_services(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['services']), 5)
        for service in response.context['services']:
            self.assertContains(response, service.service_name)


class ServicePageTests(TestCase):
    def test_list_shows_every_service(self):
        response = self.client.get(reverse('service_list'))
        self.assertEqual(response.status_code, 200)
        for service in Service.objects.all():
            self.assertContains(response, service.service_name)

    def test_search_finds_matching_services_only(self):
        response = self.client.get(reverse('service_list'), {'q': 'fan'})
        self.assertContains(response, 'Fan and light repair')
        self.assertNotContains(response, 'Fridge repair')

    def test_search_matches_word_starts_only(self):
        response = self.client.get(reverse('service_list'), {'q': 'ac'})
        self.assertContains(response, 'AC cleaning')
        self.assertContains(response, 'AC gas refill')
        self.assertNotContains(response, 'Washing machine repair')

    def test_category_filter(self):
        response = self.client.get(reverse('service_list'), {'category': 'Plumbing'})
        self.assertContains(response, 'Tap and pipe repair')
        self.assertNotContains(response, 'Fridge repair')

    def test_search_with_no_match(self):
        response = self.client.get(reverse('service_list'), {'q': 'zzz'})
        self.assertContains(response, 'No services to show.')

    def test_detail_page_shows_price(self):
        service = Service.objects.get(service_name='AC cleaning')
        response = self.client.get(service.get_absolute_url())
        self.assertContains(response, service.description)
        self.assertContains(response, 'Tk 800')

    def test_unknown_service_gives_404(self):
        response = self.client.get(reverse('service_detail', args=[9999]))
        self.assertEqual(response.status_code, 404)
