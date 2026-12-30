import re
from datetime import timedelta

from django import forms
from django.utils import timezone

from .models import Booking, ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
        widgets = {'message': forms.Textarea(attrs={'rows': 5})}


class BookingForm(forms.ModelForm):
    DAYS_AHEAD = 30

    name = forms.CharField(label='Your name', max_length=100)
    phone = forms.CharField(
        label='Mobile number',
        max_length=20,
        widget=forms.TextInput(attrs={'type': 'tel', 'placeholder': '01XXXXXXXXX'}),
    )

    field_order = ['name', 'phone', 'address', 'booking_date', 'time_slot', 'note']

    class Meta:
        model = Booking
        fields = ['address', 'booking_date', 'time_slot', 'note']
        labels = {
            'address': 'Address',
            'booking_date': 'Date',
            'time_slot': 'Time',
            'note': 'Note for the worker (optional)',
        }
        widgets = {
            'address': forms.TextInput(attrs={'placeholder': 'House, road and area'}),
            'booking_date': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
            'time_slot': forms.RadioSelect,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['time_slot'].choices = Booking.TIME_SLOTS
        # The calendar only offers the days that can be booked.
        today = timezone.localdate()
        self.fields['booking_date'].widget.attrs.update({
            'min': today.isoformat(),
            'max': (today + timedelta(days=self.DAYS_AHEAD)).isoformat(),
        })

    def clean_phone(self):
        # Accept 01712-345678 and +8801712345678 too, but always save 01712345678.
        phone = re.sub(r'[\s-]', '', self.cleaned_data['phone'])
        phone = re.sub(r'^(\+?88)(?=01)', '', phone)
        if not re.fullmatch(r'01[3-9][0-9]{8}', phone):
            raise forms.ValidationError('Enter an 11 digit mobile number, like 01712345678.')
        return phone

    def clean_booking_date(self):
        date = self.cleaned_data['booking_date']
        today = timezone.localdate()
        if date < today:
            raise forms.ValidationError('This date has passed. Choose today or a later date.')
        if date > today + timedelta(days=self.DAYS_AHEAD):
            raise forms.ValidationError(f'Choose a date within the next {self.DAYS_AHEAD} days.')
        return date

    def clean(self):
        data = super().clean()
        date, slot = data.get('booking_date'), data.get('time_slot')
        now = timezone.localtime()
        if date == now.date() and slot and int(slot[:2]) <= now.hour:
            self.add_error('time_slot', 'This time has passed today. Choose a later time or another date.')
        return data
