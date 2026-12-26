from django.shortcuts import render

# These lists are written by hand for now.
# The services will come from the database when the Service table is ready.
SERVICES = [
    {'name': 'Electrical repair', 'text': 'Fans, lights, switches and wiring.'},
    {'name': 'Plumbing', 'text': 'Leaking taps, pipes and bathroom fittings.'},
    {'name': 'AC servicing', 'text': 'Cleaning, gas refill and repair.'},
    {'name': 'Home cleaning', 'text': 'Rooms, kitchen and bathroom cleaning.'},
    {'name': 'Appliance repair', 'text': 'Fridge, washing machine and oven repair.'},
]

STEPS = [
    {'title': 'Choose a service', 'text': 'Find the work you need done and see the price.'},
    {'title': 'Pick a date and time', 'text': 'Select a time slot that suits you.'},
    {'title': 'Relax at home', 'text': 'A verified worker comes and does the job.'},
]


def home(request):
    context = {'services': SERVICES, 'steps': STEPS}
    return render(request, 'core/home.html', context)
