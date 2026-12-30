from django.db import models
from django.urls import reverse


class Service(models.Model):
    """A home service that customers can book, such as fan repair."""

    CATEGORIES = [
        ('Electrical', 'Electrical'),
        ('Plumbing', 'Plumbing'),
        ('AC', 'AC'),
        ('Cleaning', 'Cleaning'),
        ('Appliance', 'Appliance'),
    ]

    service_id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    service_name = models.CharField(max_length=100, unique=True)
    summary = models.CharField(max_length=150, help_text='One short line for the service card.')
    description = models.TextField(help_text='Shown on the service details page.')
    base_price = models.PositiveIntegerField(help_text='Starting price in taka.')

    class Meta:
        ordering = ['service_id']

    def __str__(self):
        return self.service_name

    def get_absolute_url(self):
        return reverse('service_detail', args=[self.service_id])


class ContactMessage(models.Model):
    """A message sent from the Contact page."""

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.created_at:%d %b %Y})'


class Customer(models.Model):
    """A person who books a service."""

    customer_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=11)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.phone})'


class Booking(models.Model):
    """One booking: which customer wants which service, and when."""

    TIME_SLOTS = [
        ('10:00', '10 am'),
        ('12:00', '12 pm'),
        ('14:00', '2 pm'),
        ('16:00', '4 pm'),
        ('18:00', '6 pm'),
    ]
    STATUSES = [
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    booking_id = models.AutoField(primary_key=True)
    # PROTECT stops a customer or service from being deleted while it has bookings.
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    # The address is here, because one customer can book for different places.
    address = models.CharField(max_length=250)
    booking_date = models.DateField()
    time_slot = models.CharField(max_length=5, choices=TIME_SLOTS)
    note = models.CharField(max_length=250, blank=True)
    status = models.CharField(max_length=10, choices=STATUSES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Booking {self.booking_id}: {self.service}'
