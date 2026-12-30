from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.service_list, name='service_list'),
    path('services/<int:service_id>/', views.service_detail, name='service_detail'),
    path('services/<int:service_id>/book/', views.book_service, name='book_service'),
    path('booking/done/', views.booking_done, name='booking_done'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
