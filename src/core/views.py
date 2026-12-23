from django.shortcuts import render

# Fixed list for now; it will come from the Service table once the database is ready.
SERVICES = [
    'Electrical repair',
    'Plumbing',
    'AC servicing',
    'Home cleaning',
    'Appliance repair',
]


def home(request):
    return render(request, 'core/home.html', {'services': SERVICES})
