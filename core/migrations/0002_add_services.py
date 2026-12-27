from django.db import migrations

# category, service name, summary, description, base price in taka
SERVICES = [
    ('Electrical', 'Fan and light repair', 'Repair or replace fans, lights and switches.',
     'An electrician checks the fan, light or switch, finds the fault and repairs it. '
     'New parts are charged separately and only after you agree.', 300),
    ('Plumbing', 'Tap and pipe repair', 'Fix leaking taps, pipes and joints.',
     'A plumber finds the leak and repairs or replaces the tap, pipe or joint. '
     'New parts are charged separately and only after you agree.', 350),
    ('AC', 'AC cleaning', 'Full cleaning of one split or window AC.',
     'A technician cleans the filter, indoor unit and outdoor unit, then checks the cooling.', 800),
    ('Cleaning', 'Home deep cleaning', 'Rooms, kitchen and bathroom cleaning.',
     'A cleaning team cleans the floors, kitchen and bathroom of a normal size flat. '
     'The team brings its own cleaning materials.', 2500),
    ('Appliance', 'Fridge repair', 'For fridges that are not cooling properly.',
     'A technician checks the fridge at your home and explains the problem and the cost '
     'before starting the repair.', 500),
    ('Electrical', 'House wiring check', 'Find loose, old or unsafe wiring.',
     'An electrician checks the main board, sockets and visible wiring, '
     'and tells you what needs to be fixed.', 600),
    ('Plumbing', 'Bathroom fitting', 'Install a shower, basin or commode.',
     'A plumber installs the new fitting you have bought and checks it for leaks.', 700),
    ('AC', 'AC gas refill', 'Refill gas when the AC does not cool.',
     'A technician checks for gas leaks first, then refills the gas and tests the cooling.', 2000),
    ('Cleaning', 'Sofa and carpet cleaning', 'Remove dust and stains from sofa and carpet.',
     'The sofa or carpet is vacuumed and shampooed at your home. '
     'It needs a few hours to dry.', 1000),
    ('Appliance', 'Washing machine repair', 'For machines that do not spin, fill or drain.',
     'A technician checks the machine at your home and explains the problem and the cost '
     'before starting the repair.', 500),
]


def add_services(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    for category, name, summary, description, price in SERVICES:
        Service.objects.get_or_create(
            service_name=name,
            defaults={
                'category': category,
                'summary': summary,
                'description': description,
                'base_price': price,
            },
        )


class Migration(migrations.Migration):

    dependencies = [('core', '0001_initial')]

    # Going back does nothing here; removing 0001 deletes the whole table.
    operations = [migrations.RunPython(add_services, migrations.RunPython.noop)]
