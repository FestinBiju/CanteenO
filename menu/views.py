from django.shortcuts import render
from .models import MenuItem


def menu_list(request):
    menu_items = MenuItem.objects.filter(is_available=True)
    
    # Group items by category
    categories = {}
    for item in menu_items:
        if item.category not in categories:
            categories[item.category] = []
        categories[item.category].append(item)
    
    context = {
        'categories': categories,
        'menu_items': menu_items,
    }
    return render(request, 'menu/menu_list.html', context)
