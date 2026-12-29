from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Service

CATEGORIES = [value for value, label in Service.CATEGORIES]

# From the survey in our first report.
REASONS = [
    {'problem': 'Charges are unclear or too high', 'answer': 'Every service shows its starting price first.'},
    {'problem': 'The quality of work is poor', 'answer': 'Customers will be able to rate and review each job.'},
    {'problem': 'It is hard to trust a stranger', 'answer': 'Workers will be checked with their NID before they join.'},
]


def home(request):
    # Only the first five services; the Services page shows all of them.
    context = {
        'services': Service.objects.all()[:5],
        'categories': CATEGORIES,
        'reasons': REASONS,
    }
    return render(request, 'core/home.html', context)


def word_starts_with(field, query):
    """Match the start of any word, so "ac" finds "AC" but not "machine"."""
    return Q(**{f'{field}__istartswith': query}) | Q(**{f'{field}__icontains': f' {query}'})


def service_list(request):
    query = request.GET.get('q', '').strip()
    selected = request.GET.get('category', '')
    services = Service.objects.all()
    if selected in CATEGORIES:
        services = services.filter(category=selected)
    if query:
        services = services.filter(
            word_starts_with('service_name', query)
            | word_starts_with('category', query)
            | word_starts_with('summary', query)
        )
    context = {
        'services': services,
        'query': query,
        'categories': CATEGORIES,
        'selected': selected,
    }
    return render(request, 'core/service_list.html', context)


def service_detail(request, service_id):
    service = get_object_or_404(Service, service_id=service_id)
    related = Service.objects.filter(category=service.category).exclude(service_id=service_id)
    context = {'service': service, 'related': related}
    return render(request, 'core/service_detail.html', context)


def about(request):
    return render(request, 'core/about.html', {'reasons': REASONS})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! We got your message and will reply soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})