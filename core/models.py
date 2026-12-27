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
