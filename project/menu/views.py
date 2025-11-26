from django.shortcuts import render

from menu.models import MenuItem

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def menu_view(request):
    items = MenuItem.objects.filter(parent=None)
    context = {
        'items': items,
    }
    
    return render(request, 'menu/menu.html', context)