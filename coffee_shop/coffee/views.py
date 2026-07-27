from django.shortcuts import render
from .models import CoffeeItem

# Create your views here.
def coffee_menu(request):
    # Fetch all available coffees initially
    coffees = CoffeeItem.objects.all()

    # Get search and filter query parameters from URL
    search_query = request.GET.get('search', '')
    flavor_filter = request.GET.get('flavor', '')

    # Apply search filter if query exists
    if search_query:
        coffees = coffees.filter(name__icontains=search_query)

    # Apply flavor filter if selected
    if flavor_filter:
        coffees = coffees.filter(flavor__icontains=flavor_filter)

    # Get unique flavors for the filter dropdown menu
    flavors = CoffeeItem.objects.values_list('flavor', flat=True).distinct()

    context = {
        'coffees': coffees,
        'flavors': flavors,
        'search_query': search_query,
        'selected_flavor': flavor_filter,
    }

    return render(request, 'coffee/menu.html', context)