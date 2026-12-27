from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Service

STEPS = [
    {'title': 'Choose a service', 'text': 'Find the work you need done and see the price.'},
    {'title': 'Pick a date and time', 'text': 'Select a time slot that suits you.'},
    {'title': 'Relax at home', 'text': 'A verified worker comes and does the job.'},
]


def home(request):
    # Only the first five services; the Services page shows all of them.
    context = {'services': Service.objects.all()[:5], 'steps': STEPS}
    return render(request, 'core/home.html', context)


def word_starts_with(field, query):
    """Match the start of any word, so "ac" finds "AC" but not "machine"."""
    return Q(**{f'{field}__istartswith': query}) | Q(**{f'{field}__icontains': f' {query}'})


def service_list(request):
    query = request.GET.get('q', '').strip()
    services = Service.objects.all()
    if query:
        services = services.filter(
            word_starts_with('service_name', query)
            | word_starts_with('category', query)
            | word_starts_with('summary', query)
        )
    context = {'services': services, 'query': query}
    return render(request, 'core/service_list.html', context)


def service_detail(request, service_id):
    service = get_object_or_404(Service, service_id=service_id)
    related = Service.objects.filter(category=service.category).exclude(service_id=service_id)
    context = {'service': service, 'related': related}
    return render(request, 'core/service_detail.html', context)
