from datetime import datetime, timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Booking, ContactMessage, Customer, Service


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


class BookingTests(TestCase):
    def setUp(self):
        self.service = Service.objects.get(service_name='AC cleaning')
        self.url = reverse('book_service', args=[self.service.service_id])
        self.data = {
            'name': 'Test Customer',
            'phone': '01712345678',
            'address': 'House 1, Road 2, Banani',
            'booking_date': timezone.localdate() + timedelta(days=1),
            'time_slot': '16:00',
        }

    def test_booking_is_saved_and_shown(self):
        response = self.client.post(self.url, self.data, follow=True)
        booking = Booking.objects.get()
        self.assertEqual(booking.service, self.service)
        self.assertEqual(booking.customer.phone, '01712345678')
        self.assertEqual(booking.status, 'Pending')
        self.assertContains(response, 'Booking received')
        self.assertContains(response, '4 pm')

    def test_same_customer_is_not_saved_twice(self):
        self.client.post(self.url, self.data)
        self.client.post(self.url, {**self.data, 'phone': '+88 01712-345678'})
        self.assertEqual(Booking.objects.count(), 2)
        self.assertEqual(Customer.objects.count(), 1)

    def test_wrong_details_are_not_saved(self):
        today = timezone.localdate()
        wrong = [
            {'name': ''},
            {'phone': '12345'},
            {'address': ''},
            {'booking_date': today - timedelta(days=1)},
            {'booking_date': today + timedelta(days=31)},
            {'time_slot': '03:00'},
        ]
        for change in wrong:
            with self.subTest(change):
                response = self.client.post(self.url, {**self.data, **change})
                self.assertContains(response, 'Your booking is not saved yet')
        self.assertEqual(Booking.objects.count(), 0)

    def test_time_that_has_passed_today_is_refused(self):
        now = timezone.make_aware(datetime(2027, 1, 1, 16, 30))
        with patch('django.utils.timezone.now', return_value=now):
            data = {**self.data, 'booking_date': '2027-01-01'}
            response = self.client.post(self.url, {**data, 'time_slot': '16:00'})
            self.assertContains(response, 'This time has passed today')
            self.client.post(self.url, {**data, 'time_slot': '18:00'})
        self.assertEqual(Booking.objects.count(), 1)

    def test_other_people_cannot_see_the_booking(self):
        self.client.post(self.url, self.data)
        response = self.client_class().get(reverse('booking_done'))
        self.assertRedirects(response, reverse('service_list'))


class AboutAndContactTests(TestCase):
    def test_about_page_opens(self):
        self.assertContains(self.client.get(reverse('about')), 'Our team')

    def test_contact_message_is_saved(self):
        data = {'name': 'Test', 'email': 'test@example.com', 'message': 'Hello'}
        response = self.client.post(reverse('contact'), data, follow=True)
        self.assertContains(response, 'We got your message')
        self.assertEqual(ContactMessage.objects.count(), 1)
